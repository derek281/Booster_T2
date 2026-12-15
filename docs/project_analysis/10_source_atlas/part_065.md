# Source atlas · Part 65

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_064.md) · [Next part](part_066.md)

<a id="f-671bd949e42f29"></a>

#### 10.671 Booster_T2/dashboard/frontend/src/test/fixtures/safety_booster_mock.json

- Package and format — · json · test/development. 438 lines.
- Role safety booster mock — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791063217392.181,
    4    "name": "Booster T2",
    5    "observation_only": true,
    6    "summary": {
    7      "movement_commands": "ALLOWED",
    8      "stop_command": "ALLOWED",
    9      "physical_execution": "DENIED",
   10      "hardware_acceptance": "NOT_ACCEPTED",
   11      "unknown_facts": 0,
   12      "warnings": 2,
   13      "faults": 0,
   14      "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority."
   15    },
   16    "command_permissions": [
   17      {
   18        "key": "command_movement",
   19        "label": "Movement commands (teleop motion, physical motions)",
   20        "source": "POLICY",
   21        "status": "ALLOWED",
   22        "value": "allowed",
   23        "detail": "Permitted by the Stage 21 command policy",
   24        "freshness": null,
   25        "simulated": false
   26      },
   27      {
   28        "key": "command_stop",
   29        "label": "Teleop STOP",
   30        "source": "POLICY",
   31        "status": "ALLOWED",
   32        "value": "allowed",
   33        "detail": "Permitted by the Stage 21 command policy",
   34        "freshness": null,
   35        "simulated": false
   36      },
   37      {
   38        "key": "command_software",
   39        "label": "Software-only requests (dry run, simulation)",
   40        "source": "POLICY",
   41        "status": "ALLOWED",
   42        "value": "allowed",
   43        "detail": "Permitted by the Stage 21 command policy",
   44        "freshness": null,
   45        "simulated": false
   46      }
   47    ],
   48    "stop": {
   49      "key": "stop_semantics",
   50      "label": "STOP semantics",
   51      "source": "POLICY",
   52      "status": "INFO",
   53      "value": "teleop stop",
   54      "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.",
   55      "freshness": null,
   56      "simulated": false
   57    },
   58    "connection": [
   59      {
   60        "key": "runtime_state",
   61        "label": "Runtime",
   62        "source": "RUNTIME",
   63        "status": "OK",
   64        "value": "RUNNING",
   65        "detail": "Mock feed: simulated robot data",
   66        "freshness": null,
   67        "simulated": false
   68      },
   69      {
   70        "key": "connection",
   71        "label": "Connection",
   72        "source": "RUNTIME",
   73        "status": "OK",
   74        "value": "CONNECTED",
   75        "detail": "Mock feed: CONNECTED",
   76        "freshness": null,
   77        "simulated": false
   78      },
   79      {
   80        "key": "telemetry",
   81        "label": "Telemetry freshness",
   82        "source": "RUNTIME",
   83        "status": "OK",
   84        "value": "FRESH",
   85        "detail": "0 ms old (stale after 1000 ms)",
   86        "freshness": {
   87          "received": true,
   88          "last_update": 1791063217387.2742,
   89          "age_ms": 0,
   90          "stale": false,
   91          "stale_after_ms": 1000
   92        },
   93        "simulated": false
   94      }
   95    ],
   96    "physical_execution": {
   97      "key": "physical_execution",
   98      "label": "Physical execution",
   99      "source": "POLICY",
  100      "status": "DENIED",
  101      "value": "denied",
  102      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete",
  103      "freshness": null,
  104      "simulated": false
  105    },
  106    "physical_prerequisites": [
  107      {
  108        "key": "supports_physical",
  109        "label": "Robot has a hardware adapter",
  110        "source": "RUNTIME",
  111        "status": "MET",
  112        "value": "yes",
  113        "detail": "",
  114        "freshness": null,
  115        "simulated": false
  116      },
  117      {
  118        "key": "backend_configured",
  119        "label": "Hardware backend configured",
  120        "source": "RUNTIME",
  121        "status": "NOT_MET",
  122        "value": "no",
  123        "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy",
  124        "freshness": null,
  125        "simulated": false
  126      },
  127      {
  128        "key": "policy_enabled",
  129        "label": "Physical execution policy enabled",
  130        "source": "POLICY",
  131        "status": "NOT_MET",
  132        "value": "no",
  133        "detail": "",
  134        "freshness": null,
  135        "simulated": false
  136      },
  137      {
  138        "key": "target_active",
  139        "label": "Robot is the active robot",
  140        "source": "RUNTIME",
  141        "status": "MET",
  142        "value": "yes",
  143        "detail": "",
  144        "freshness": null,
  145        "simulated": false
  146      },
  147      {
  148        "key": "not_switching",
  149        "label": "No robot switch in progress",
  150        "source": "RUNTIME",
  151        "status": "MET",
  152        "value": "yes",
  153        "detail": "",
  154        "freshness": null,
  155        "simulated": false
  156      },
  157      {
  158        "key": "runtime_ready",
  159        "label": "Runtime running",
  160        "source": "RUNTIME",
  161        "status": "MET",
  162        "value": "yes",
  163        "detail": "",
  164        "freshness": null,
  165        "simulated": false
  166      },
  167      {
  168        "key": "link_connected",
  169        "label": "Command path connected",
  170        "source": "RUNTIME",
  171        "status": "MET",
  172        "value": "yes",
  173        "detail": "",
  174        "freshness": null,
  175        "simulated": false
  176      },
  177      {
  178        "key": "telemetry_fresh",
  179        "label": "Telemetry fresh",
  180        "source": "RUNTIME",
  181        "status": "MET",
  182        "value": "yes",
  183        "detail": "",
  184        "freshness": null,
  185        "simulated": false
  186      },
  187      {
  188        "key": "capability_available",
  189        "label": "Motions capability available",
  190        "source": "RUNTIME",
  191        "status": "MET",
  192        "value": "yes",
  193        "detail": "",
  194        "freshness": null,
  195        "simulated": false
  196      },
  197      {
  198        "key": "robot_prerequisites_met",
  199        "label": "Robot-specific prerequisites met",
  200        "source": "RUNTIME",
  201        "status": "NOT_MET",
  202        "value": "no",
  203        "detail": "",
  204        "freshness": null,
  205        "simulated": false
  206      }
  207    ],
  208    "hardware_acceptance": {
  209      "key": "hardware_acceptance",
  210      "label": "Hardware acceptance",
  211      "source": "POLICY",
  212      "status": "NOT_MET",
  213      "value": "NOT_ACCEPTED",
  214      "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment",
  215      "freshness": null,
  216      "simulated": false
  217    },
  218    "robot_prerequisites": [
  219      {
  220        "key": "action_interface",
  221        "label": "Booster action interface loaded",
  222        "source": "RUNTIME",
  223        "status": "MET",
  224        "value": "yes",
  225        "detail": "",
  226        "freshness": null,
  227        "simulated": false
  228      },
  229      {
  230        "key": "port_physical_gate",
  231        "label": "Booster action port physical switch",
  232        "source": "POLICY",
  233        "status": "NOT_MET",
  234        "value": "no",
  235        "detail": "The port is built with physical execution off",
  236        "freshness": null,
  237        "simulated": false
  238      }
  239    ],
  240    "robot_reported": [
  241      {
  242        "key": "fall_state",
  243        "label": "Fall state",
  244        "source": "ROBOT",
  245        "status": "OK",
  246        "value": "IS_READY",
  247        "detail": "Simulated (mock feed): Robot fall detector (/fall_down)",
  248        "freshness": {
  249          "received": true,
  250          "last_update": 1791063217255.5874,
  251          "age_ms": 136,
  252          "stale": false,
  253          "stale_after_ms": 0
  254        },
  255        "simulated": true
  256      },
  257      {
  258        "key": "recovery_available",
  259        "label": "Recovery available",
  260        "source": "ROBOT",
  261        "status": "INFO",
  262        "value": "no",
  263        "detail": "Simulated (mock feed): Robot fall detector (/fall_down)",
  264        "freshness": null,
  265        "simulated": true
  266      },
  267      {
  268        "key": "robot_mode",
  269        "label": "Robot mode",
  270        "source": "ROBOT",
  271        "status": "INFO",
  272        "value": "PREPARE",
  273        "detail": "Simulated (mock feed): Robot state (/robot_states)",
  274        "freshness": {
  275          "received": true,
  276          "last_update": 1791063217387.286,
  277          "age_ms": 5,
  278          "stale": false,
  279          "stale_after_ms": 3000
  280        },
  281        "simulated": true
  282      },
  283      {
  284        "key": "teleop_stop_required",
  285        "label": "Teleop stop required",
  286        "source": "ROBOT",
  287        "status": "WARNING",
  288        "value": "yes",
  289        "detail": "Simulated (mock feed): Booster teleop core status: NO_COMMAND",
  290        "freshness": {
  291          "received": true,
  292          "last_update": 1791063217387.098,
  293          "age_ms": 5,
  294          "stale": false,
  295          "stale_after_ms": 1000
  296        },
  297        "simulated": true
  298      },
  299      {
  300        "key": "teleop_watchdog",
  301        "label": "Teleop command watchdog",
  302        "source": "ROBOT",
  303        "status": "WARNING",
  304        "value": "no",
  305        "detail": "Simulated (mock feed): Booster teleop core status: command freshness watchdog",
  306        "freshness": {
  307          "received": true,
  308          "last_update": 1791063217387.098,
  309          "age_ms": 5,
  310          "stale": false,
  311          "stale_after_ms": 1000
  312        },
  313        "simulated": true
  314      },
  315      {
  316        "key": "teleop_limits",
  317        "label": "Teleop velocity limits",
  318        "source": "ROBOT",
  319        "status": "OK",
  320        "value": "yes",
  321        "detail": "Simulated (mock feed): Booster teleop core status: command within limits",
  322        "freshness": {
  323          "received": true,
  324          "last_update": 1791063217387.098,
  325          "age_ms": 5,
  326          "stale": false,
  327          "stale_after_ms": 1000
  328        },
  329        "simulated": true
  330      },
  331      {
  332        "key": "teleop_deadman",
  333        "label": "Deadman held",
  334        "source": "ROBOT",
  335        "status": "INFO",
  336        "value": "no",
  337        "detail": "Simulated (mock feed): Booster teleop core status",
  338        "freshness": {
  339          "received": true,
  340          "last_update": 1791063217387.098,
  341          "age_ms": 5,
  342          "stale": false,
  343          "stale_after_ms": 1000
  344        },
  345        "simulated": true
  346      },
  347      {
  348        "key": "teleop_dry_run_only",
  349        "label": "Teleop core dry run only",
  350        "source": "ROBOT",
  351        "status": "INFO",
  352        "value": "yes",
  353        "detail": "Simulated (mock feed): Booster teleop core status: commands are evaluated, not executed, while yes",
  354        "freshness": null,
  355        "simulated": true
  356      },
  357      {
  358        "key": "application_state",
  359        "label": "Application state",
  360        "source": "ROBOT",
  361        "status": "INFO",
  362        "value": "ACTIVE",
  363        "detail": "Simulated (mock feed): Booster application state machine (bridge status)",
  364        "freshness": {
  365          "received": true,
  366          "last_update": 1791063217256.572,
  367          "age_ms": 135,
  368          "stale": false,
  369          "stale_after_ms": 2000
  370        },
  371        "simulated": true
  372      },
  373      {
  374        "key": "bridge_execution_enabled",
  375        "label": "Bridge execution enabled",
  376        "source": "ROBOT",
  377        "status": "INFO",
  378        "value": "no",
  379        "detail": "Simulated (mock feed): Booster bridge status (reported, not decided here)",
  380        "freshness": null,
  381        "simulated": true
  382      }
  383    ],
  384    "hazardous_actions": [
  385      {
  386        "action_id": "mode_damping",
  387        "label": "Damping",
  388        "hazard": "Motors go limp: the robot may fall unless supported",
  389        "protected": true,
  390        "modes": [
  391          "dry_run"
  392        ],
  393        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  394      },
  395      {
  396        "action_id": "lie_down",
  397        "label": "Lie Down",
  398        "hazard": null,
  399        "protected": true,
  400        "modes": [
  401          "dry_run"
  402        ],
  403        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  404      },
  405      {
  406        "action_id": "dance_bow_and_arrow",
  407        "label": "Bow and Arrow",
  408        "hazard": "Whole-body motion: clear space around the robot",
  409        "protected": false,
  410        "modes": [
  411          "dry_run",
  412          "simulate"
  413        ],
  414        "detail": ""
  415      },
  416      {
  417        "action_id": "dance_charleston",
  418        "label": "Charleston",
  419        "hazard": "Whole-body motion: clear space around the robot",
  420        "protected": false,
  421        "modes": [
  422          "dry_run",
  423          "simulate"
  424        ],
  425        "detail": ""
  426      }
  427    ],
  428    "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",
  429    "issues": [
  430      {
  431        "severity": "INFO",
  432        "code": "DATA_SIMULATED",
  433        "message": "Mock mode: all robot data is simulated",
  434        "subsystem": "dashboard",
  435        "source": "RUNTIME"
  436      }
  437    ]
  438  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791063217392.181, | Configuration field | Sets server_time to 1791063217392.181,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Booster T2", | Configuration field | Sets name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "observation_only": true, | Configuration field | Sets observation_only to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "summary": { | Configuration field | Sets summary to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "movement_commands": "ALLOWED", | Configuration field | Sets movement_commands to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "stop_command": "ALLOWED", | Configuration field | Sets stop_command to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": "DENIED", | Configuration field | Sets physical_execution to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "unknown_facts": 0, | Configuration field | Sets unknown_facts to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "warnings": 2, | Configuration field | Sets warnings to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "faults": 0, | Configuration field | Sets faults to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority." | Configuration field | Sets statement to "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "key": "command_movement", | Configuration field | Sets key to "command_movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "label": "Movement commands (teleop motion, physical motions)", | Configuration field | Sets label to "Movement commands (teleop motion, physical motions)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "status": "ALLOWED", | Configuration field | Sets status to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "value": "allowed", | Configuration field | Sets value to "allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "detail": "Permitted by the Stage 21 command policy", | Configuration field | Sets detail to "Permitted by the Stage 21 command policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "key": "command_stop", | Configuration field | Sets key to "command_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "label": "Teleop STOP", | Configuration field | Sets label to "Teleop STOP",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "status": "ALLOWED", | Configuration field | Sets status to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "value": "allowed", | Configuration field | Sets value to "allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "detail": "Permitted by the Stage 21 command policy", | Configuration field | Sets detail to "Permitted by the Stage 21 command policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "command_software", | Configuration field | Sets key to "command_software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "Software-only requests (dry run, simulation)", | Configuration field | Sets label to "Software-only requests (dry run, simulation)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "status": "ALLOWED", | Configuration field | Sets status to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": "allowed", | Configuration field | Sets value to "allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "Permitted by the Stage 21 command policy", | Configuration field | Sets detail to "Permitted by the Stage 21 command policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "stop": { | Configuration field | Sets stop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "key": "stop_semantics", | Configuration field | Sets key to "stop_semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "label": "STOP semantics", | Configuration field | Sets label to "STOP semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "value": "teleop stop", | Configuration field | Sets value to "teleop stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.", | Configuration field | Sets detail to "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switchi…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | "connection": [ | Configuration field | Sets connection to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "key": "runtime_state", | Configuration field | Sets key to "runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "label": "Runtime", | Configuration field | Sets label to "Runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "value": "RUNNING", | Configuration field | Sets value to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "detail": "Mock feed: simulated robot data", | Configuration field | Sets detail to "Mock feed: simulated robot data",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "key": "connection", | Configuration field | Sets key to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Connection", | Configuration field | Sets label to "Connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "value": "CONNECTED", | Configuration field | Sets value to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "detail": "Mock feed: CONNECTED", | Configuration field | Sets detail to "Mock feed: CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Telemetry freshness", | Configuration field | Sets label to "Telemetry freshness",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "value": "FRESH", | Configuration field | Sets value to "FRESH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "detail": "0 ms old (stale after 1000 ms)", | Configuration field | Sets detail to "0 ms old (stale after 1000 ms)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "last_update": 1791063217387.2742, | Configuration field | Sets last_update to 1791063217387.2742,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | "physical_execution": { | Configuration field | Sets physical_execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "key": "physical_execution", | Configuration field | Sets key to "physical_execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "label": "Physical execution", | Configuration field | Sets label to "Physical execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "value": "denied", | Configuration field | Sets value to "denied",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete", | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware ac…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | "physical_prerequisites": [ | Configuration field | Sets physical_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "label": "Robot has a hardware adapter", | Configuration field | Sets label to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "label": "Hardware backend configured", | Configuration field | Sets label to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy", | Configuration field | Sets detail to "no Booster RPC service is configured for this process; physical execution is disabled by policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "label": "Physical execution policy enabled", | Configuration field | Sets label to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "label": "Robot is the active robot", | Configuration field | Sets label to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "label": "No robot switch in progress", | Configuration field | Sets label to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "label": "Runtime running", | Configuration field | Sets label to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "label": "Command path connected", | Configuration field | Sets label to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "label": "Telemetry fresh", | Configuration field | Sets label to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "label": "Motions capability available", | Configuration field | Sets label to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "label": "Robot-specific prerequisites met", | Configuration field | Sets label to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | "hardware_acceptance": { | Configuration field | Sets hardware_acceptance to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "key": "hardware_acceptance", | Configuration field | Sets key to "hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "label": "Hardware acceptance", | Configuration field | Sets label to "Hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "value": "NOT_ACCEPTED", | Configuration field | Sets value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment", | Configuration field | Sets detail to "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environmen…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | "robot_prerequisites": [ | Configuration field | Sets robot_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | "key": "action_interface", | Configuration field | Sets key to "action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "label": "Booster action interface loaded", | Configuration field | Sets label to "Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | "key": "port_physical_gate", | Configuration field | Sets key to "port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "label": "Booster action port physical switch", | Configuration field | Sets label to "Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "detail": "The port is built with physical execution off", | Configuration field | Sets detail to "The port is built with physical execution off",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | "robot_reported": [ | Configuration field | Sets robot_reported to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | "key": "fall_state", | Configuration field | Sets key to "fall_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "label": "Fall state", | Configuration field | Sets label to "Fall state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "value": "IS_READY", | Configuration field | Sets value to "IS_READY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "detail": "Simulated (mock feed): Robot fall detector (/fall_down)", | Configuration field | Sets detail to "Simulated (mock feed): Robot fall detector (/fall_down)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "last_update": 1791063217255.5874, | Configuration field | Sets last_update to 1791063217255.5874,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "age_ms": 136, | Configuration field | Sets age_ms to 136,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | "key": "recovery_available", | Configuration field | Sets key to "recovery_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "label": "Recovery available", | Configuration field | Sets label to "Recovery available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "detail": "Simulated (mock feed): Robot fall detector (/fall_down)", | Configuration field | Sets detail to "Simulated (mock feed): Robot fall detector (/fall_down)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | "key": "robot_mode", | Configuration field | Sets key to "robot_mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "label": "Robot mode", | Configuration field | Sets label to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "value": "PREPARE", | Configuration field | Sets value to "PREPARE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "detail": "Simulated (mock feed): Robot state (/robot_states)", | Configuration field | Sets detail to "Simulated (mock feed): Robot state (/robot_states)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "last_update": 1791063217387.286, | Configuration field | Sets last_update to 1791063217387.286,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "age_ms": 5, | Configuration field | Sets age_ms to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | "key": "teleop_stop_required", | Configuration field | Sets key to "teleop_stop_required",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "label": "Teleop stop required", | Configuration field | Sets label to "Teleop stop required",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "status": "WARNING", | Configuration field | Sets status to "WARNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "detail": "Simulated (mock feed): Booster teleop core status: NO_COMMAND", | Configuration field | Sets detail to "Simulated (mock feed): Booster teleop core status: NO_COMMAND",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "last_update": 1791063217387.098, | Configuration field | Sets last_update to 1791063217387.098,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "age_ms": 5, | Configuration field | Sets age_ms to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | "key": "teleop_watchdog", | Configuration field | Sets key to "teleop_watchdog",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "label": "Teleop command watchdog", | Configuration field | Sets label to "Teleop command watchdog",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "status": "WARNING", | Configuration field | Sets status to "WARNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "detail": "Simulated (mock feed): Booster teleop core status: command freshness watchdog", | Configuration field | Sets detail to "Simulated (mock feed): Booster teleop core status: command freshness watchdog",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | "last_update": 1791063217387.098, | Configuration field | Sets last_update to 1791063217387.098,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "age_ms": 5, | Configuration field | Sets age_ms to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | "key": "teleop_limits", | Configuration field | Sets key to "teleop_limits",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "label": "Teleop velocity limits", | Configuration field | Sets label to "Teleop velocity limits",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "detail": "Simulated (mock feed): Booster teleop core status: command within limits", | Configuration field | Sets detail to "Simulated (mock feed): Booster teleop core status: command within limits",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "last_update": 1791063217387.098, | Configuration field | Sets last_update to 1791063217387.098,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "age_ms": 5, | Configuration field | Sets age_ms to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | "key": "teleop_deadman", | Configuration field | Sets key to "teleop_deadman",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "label": "Deadman held", | Configuration field | Sets label to "Deadman held",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "detail": "Simulated (mock feed): Booster teleop core status", | Configuration field | Sets detail to "Simulated (mock feed): Booster teleop core status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "last_update": 1791063217387.098, | Configuration field | Sets last_update to 1791063217387.098,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "age_ms": 5, | Configuration field | Sets age_ms to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 347 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | "key": "teleop_dry_run_only", | Configuration field | Sets key to "teleop_dry_run_only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "label": "Teleop core dry run only", | Configuration field | Sets label to "Teleop core dry run only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "detail": "Simulated (mock feed): Booster teleop core status: commands are evaluated, not executed, while yes", | Configuration field | Sets detail to "Simulated (mock feed): Booster teleop core status: commands are evaluated, not executed, while yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | "key": "application_state", | Configuration field | Sets key to "application_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "label": "Application state", | Configuration field | Sets label to "Application state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "value": "ACTIVE", | Configuration field | Sets value to "ACTIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "detail": "Simulated (mock feed): Booster application state machine (bridge status)", | Configuration field | Sets detail to "Simulated (mock feed): Booster application state machine (bridge status)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "last_update": 1791063217256.572, | Configuration field | Sets last_update to 1791063217256.572,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "age_ms": 135, | Configuration field | Sets age_ms to 135,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "stale_after_ms": 2000 | Configuration field | Sets stale_after_ms to 2000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | "key": "bridge_execution_enabled", | Configuration field | Sets key to "bridge_execution_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "label": "Bridge execution enabled", | Configuration field | Sets label to "Bridge execution enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "source": "ROBOT", | Configuration field | Sets source to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "detail": "Simulated (mock feed): Booster bridge status (reported, not decided here)", | Configuration field | Sets detail to "Simulated (mock feed): Booster bridge status (reported, not decided here)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "simulated": true | Configuration field | Sets simulated to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 | "hazardous_actions": [ | Configuration field | Sets hazardous_actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "label": "Damping", | Configuration field | Sets label to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "hazard": "Motors go limp: the robot may fall unless supported", | Configuration field | Sets hazard to "Motors go limp: the robot may fall unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 | "action_id": "lie_down", | Configuration field | Sets action_id to "lie_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "label": "Lie Down", | Configuration field | Sets label to "Lie Down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 403 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | "action_id": "dance_bow_and_arrow", | Configuration field | Sets action_id to "dance_bow_and_arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "label": "Bow and Arrow", | Configuration field | Sets label to "Bow and Arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 417 | "action_id": "dance_charleston", | Configuration field | Sets action_id to "dance_charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "label": "Charleston", | Configuration field | Sets label to "Charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 425 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only", | Configuration field | Sets hazardous_actions_detail to "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 431 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "code": "DATA_SIMULATED", | Configuration field | Sets code to "DATA_SIMULATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "message": "Mock mode: all robot data is simulated", | Configuration field | Sets message to "Mock mode: all robot data is simulated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "subsystem": "dashboard", | Configuration field | Sets subsystem to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 437 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 438 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ddd4c734e650a4"></a>

#### 10.672 Booster_T2/dashboard/frontend/src/test/fixtures/safety_booster_offline.json

- Package and format — · json · test/development. 351 lines.
- Role safety booster offline — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791063217542.4463,
    4    "name": "Booster T2",
    5    "observation_only": true,
    6    "summary": {
    7      "movement_commands": "DENIED",
    8      "stop_command": "ALLOWED",
    9      "physical_execution": "DENIED",
   10      "hardware_acceptance": "NOT_ACCEPTED",
   11      "unknown_facts": 6,
   12      "warnings": 4,
   13      "faults": 0,
   14      "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority."
   15    },
   16    "command_permissions": [
   17      {
   18        "key": "command_movement",
   19        "label": "Movement commands (teleop motion, physical motions)",
   20        "source": "POLICY",
   21        "status": "DENIED",
   22        "value": "robot_offline",
   23        "detail": "movement command refused: booster_t2 is OFFLINE; only STOP is accepted",
   24        "freshness": null,
   25        "simulated": false
   26      },
   27      {
   28        "key": "command_stop",
   29        "label": "Teleop STOP",
   30        "source": "POLICY",
   31        "status": "ALLOWED",
   32        "value": "allowed",
   33        "detail": "Permitted by the Stage 21 command policy",
   34        "freshness": null,
   35        "simulated": false
   36      },
   37      {
   38        "key": "command_software",
   39        "label": "Software-only requests (dry run, simulation)",
   40        "source": "POLICY",
   41        "status": "ALLOWED",
   42        "value": "allowed",
   43        "detail": "Permitted by the Stage 21 command policy",
   44        "freshness": null,
   45        "simulated": false
   46      }
   47    ],
   48    "stop": {
   49      "key": "stop_semantics",
   50      "label": "STOP semantics",
   51      "source": "POLICY",
   52      "status": "INFO",
   53      "value": "teleop stop",
   54      "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.",
   55      "freshness": null,
   56      "simulated": false
   57    },
   58    "connection": [
   59      {
   60        "key": "runtime_state",
   61        "label": "Runtime",
   62        "source": "RUNTIME",
   63        "status": "OK",
   64        "value": "RUNNING",
   65        "detail": "Robot: No data on /low_state: robot not reachable on this network?",
   66        "freshness": null,
   67        "simulated": false
   68      },
   69      {
   70        "key": "connection",
   71        "label": "Connection",
   72        "source": "RUNTIME",
   73        "status": "WARNING",
   74        "value": "OFFLINE",
   75        "detail": "ROS 2: CONNECTED; Robot: OFFLINE",
   76        "freshness": null,
   77        "simulated": false
   78      },
   79      {
   80        "key": "telemetry",
   81        "label": "Telemetry freshness",
   82        "source": "UNAVAILABLE",
   83        "status": "UNKNOWN",
   84        "value": null,
   85        "detail": "Nothing received yet",
   86        "freshness": null,
   87        "simulated": false
   88      }
   89    ],
   90    "physical_execution": {
   91      "key": "physical_execution",
   92      "label": "Physical execution",
   93      "source": "POLICY",
   94      "status": "DENIED",
   95      "value": "denied",
   96      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, command path connected, robot-specific prerequisites met, hardware acceptance complete",
   97      "freshness": null,
   98      "simulated": false
   99    },
  100    "physical_prerequisites": [
  101      {
  102        "key": "supports_physical",
  103        "label": "Robot has a hardware adapter",
  104        "source": "RUNTIME",
  105        "status": "MET",
  106        "value": "yes",
  107        "detail": "",
  108        "freshness": null,
  109        "simulated": false
  110      },
  111      {
  112        "key": "backend_configured",
  113        "label": "Hardware backend configured",
  114        "source": "RUNTIME",
  115        "status": "NOT_MET",
  116        "value": "no",
  117        "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy",
  118        "freshness": null,
  119        "simulated": false
  120      },
  121      {
  122        "key": "policy_enabled",
  123        "label": "Physical execution policy enabled",
  124        "source": "POLICY",
  125        "status": "NOT_MET",
  126        "value": "no",
  127        "detail": "",
  128        "freshness": null,
  129        "simulated": false
  130      },
  131      {
  132        "key": "target_active",
  133        "label": "Robot is the active robot",
  134        "source": "RUNTIME",
  135        "status": "MET",
  136        "value": "yes",
  137        "detail": "",
  138        "freshness": null,
  139        "simulated": false
  140      },
  141      {
  142        "key": "not_switching",
  143        "label": "No robot switch in progress",
  144        "source": "RUNTIME",
  145        "status": "MET",
  146        "value": "yes",
  147        "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",
  148        "freshness": null,
  149        "simulated": false
  150      },
  151      {
  152        "key": "runtime_ready",
  153        "label": "Runtime running",
  154        "source": "RUNTIME",
  155        "status": "MET",
  156        "value": "yes",
  157        "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",
  158        "freshness": null,
  159        "simulated": false
  160      },
  161      {
  162        "key": "link_connected",
  163        "label": "Command path connected",
  164        "source": "RUNTIME",
  165        "status": "NOT_MET",
  166        "value": "no",
  167        "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",
  168        "freshness": null,
  169        "simulated": false
  170      },
  171      {
  172        "key": "telemetry_fresh",
  173        "label": "Telemetry fresh",
  174        "source": "UNAVAILABLE",
  175        "status": "UNKNOWN",
  176        "value": null,
  177        "detail": "not evaluated: an earlier check refused",
  178        "freshness": null,
  179        "simulated": false
  180      },
  181      {
  182        "key": "capability_available",
  183        "label": "Motions capability available",
  184        "source": "RUNTIME",
  185        "status": "MET",
  186        "value": "yes",
  187        "detail": "",
  188        "freshness": null,
  189        "simulated": false
  190      },
  191      {
  192        "key": "robot_prerequisites_met",
  193        "label": "Robot-specific prerequisites met",
  194        "source": "RUNTIME",
  195        "status": "NOT_MET",
  196        "value": "no",
  197        "detail": "",
  198        "freshness": null,
  199        "simulated": false
  200      }
  201    ],
  202    "hardware_acceptance": {
  203      "key": "hardware_acceptance",
  204      "label": "Hardware acceptance",
  205      "source": "POLICY",
  206      "status": "NOT_MET",
  207      "value": "NOT_ACCEPTED",
  208      "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment",
  209      "freshness": null,
  210      "simulated": false
  211    },
  212    "robot_prerequisites": [
  213      {
  214        "key": "action_interface",
  215        "label": "Booster action interface loaded",
  216        "source": "RUNTIME",
  217        "status": "MET",
  218        "value": "yes",
  219        "detail": "",
  220        "freshness": null,
  221        "simulated": false
  222      },
  223      {
  224        "key": "port_physical_gate",
  225        "label": "Booster action port physical switch",
  226        "source": "POLICY",
  227        "status": "NOT_MET",
  228        "value": "no",
  229        "detail": "The port is built with physical execution off",
  230        "freshness": null,
  231        "simulated": false
  232      }
  233    ],
  234    "robot_reported": [
  235      {
  236        "key": "fall_state",
  237        "label": "Fall state",
  238        "source": "UNAVAILABLE",
  239        "status": "UNKNOWN",
  240        "value": null,
  241        "detail": "No report on /fall_down",
  242        "freshness": null,
  243        "simulated": false
  244      },
  245      {
  246        "key": "robot_mode",
  247        "label": "Robot mode",
  248        "source": "UNAVAILABLE",
  249        "status": "UNKNOWN",
  250        "value": null,
  251        "detail": "No current report on /robot_states",
  252        "freshness": null,
  253        "simulated": false
  254      },
  255      {
  256        "key": "teleop_core",
  257        "label": "Teleop core status",
  258        "source": "UNAVAILABLE",
  259        "status": "UNKNOWN",
  260        "value": null,
  261        "detail": "No current teleop core status",
  262        "freshness": null,
  263        "simulated": false
  264      },
  265      {
  266        "key": "application_state",
  267        "label": "Application state",
  268        "source": "UNAVAILABLE",
  269        "status": "UNKNOWN",
  270        "value": null,
  271        "detail": "No current bridge status",
  272        "freshness": null,
  273        "simulated": false
  274      }
  275    ],
  276    "hazardous_actions": [
  277      {
  278        "action_id": "mode_damping",
  279        "label": "Damping",
  280        "hazard": "Motors go limp: the robot may fall unless supported",
  281        "protected": true,
  282        "modes": [
  283          "dry_run"
  284        ],
  285        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  286      },
  287      {
  288        "action_id": "lie_down",
  289        "label": "Lie Down",
  290        "hazard": null,
  291        "protected": true,
  292        "modes": [
  293          "dry_run"
  294        ],
  295        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  296      },
  297      {
  298        "action_id": "dance_bow_and_arrow",
  299        "label": "Bow and Arrow",
  300        "hazard": "Whole-body motion: clear space around the robot",
  301        "protected": false,
  302        "modes": [
  303          "dry_run",
  304          "simulate"
  305        ],
  306        "detail": ""
  307      },
  308      {
  309        "action_id": "dance_charleston",
  310        "label": "Charleston",
  311        "hazard": "Whole-body motion: clear space around the robot",
  312        "protected": false,
  313        "modes": [
  314          "dry_run",
  315          "simulate"
  316        ],
  317        "detail": ""
  318      }
  319    ],
  320    "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",
  321    "issues": [
  322      {
  323        "severity": "WARN",
  324        "code": "ROS_TRANSPORT",
  325        "message": "No bridge status received",
  326        "subsystem": "ros",
  327        "source": "RUNTIME"
  328      },
  329      {
  330        "severity": "WARN",
  331        "code": "ROS_TRANSPORT",
  332        "message": "No teleop status received",
  333        "subsystem": "ros",
  334        "source": "RUNTIME"
  335      },
  336      {
  337        "severity": "WARN",
  338        "code": "ROBOT_STATE",
  339        "message": "No data on /low_state: robot not reachable on this network?",
  340        "subsystem": "robot",
  341        "source": "ROBOT"
  342      },
  343      {
  344        "severity": "INFO",
  345        "code": "COMMANDS_UNAVAILABLE",
  346        "message": "Commands unavailable: movement command refused: booster_t2 is OFFLINE; only STOP is accepted",
  347        "subsystem": "commands",
  348        "source": "RUNTIME"
  349      }
  350    ]
  351  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791063217542.4463, | Configuration field | Sets server_time to 1791063217542.4463,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Booster T2", | Configuration field | Sets name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "observation_only": true, | Configuration field | Sets observation_only to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "summary": { | Configuration field | Sets summary to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "movement_commands": "DENIED", | Configuration field | Sets movement_commands to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "stop_command": "ALLOWED", | Configuration field | Sets stop_command to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": "DENIED", | Configuration field | Sets physical_execution to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "unknown_facts": 6, | Configuration field | Sets unknown_facts to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "warnings": 4, | Configuration field | Sets warnings to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "faults": 0, | Configuration field | Sets faults to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority." | Configuration field | Sets statement to "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "key": "command_movement", | Configuration field | Sets key to "command_movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "label": "Movement commands (teleop motion, physical motions)", | Configuration field | Sets label to "Movement commands (teleop motion, physical motions)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "value": "robot_offline", | Configuration field | Sets value to "robot_offline",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "detail": "movement command refused: booster_t2 is OFFLINE; only STOP is accepted", | Configuration field | Sets detail to "movement command refused: booster_t2 is OFFLINE; only STOP is accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "key": "command_stop", | Configuration field | Sets key to "command_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "label": "Teleop STOP", | Configuration field | Sets label to "Teleop STOP",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "status": "ALLOWED", | Configuration field | Sets status to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "value": "allowed", | Configuration field | Sets value to "allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "detail": "Permitted by the Stage 21 command policy", | Configuration field | Sets detail to "Permitted by the Stage 21 command policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "command_software", | Configuration field | Sets key to "command_software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "Software-only requests (dry run, simulation)", | Configuration field | Sets label to "Software-only requests (dry run, simulation)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "status": "ALLOWED", | Configuration field | Sets status to "ALLOWED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": "allowed", | Configuration field | Sets value to "allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "Permitted by the Stage 21 command policy", | Configuration field | Sets detail to "Permitted by the Stage 21 command policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "stop": { | Configuration field | Sets stop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "key": "stop_semantics", | Configuration field | Sets key to "stop_semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "label": "STOP semantics", | Configuration field | Sets label to "STOP semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "value": "teleop stop", | Configuration field | Sets value to "teleop stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.", | Configuration field | Sets detail to "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switchi…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | "connection": [ | Configuration field | Sets connection to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "key": "runtime_state", | Configuration field | Sets key to "runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "label": "Runtime", | Configuration field | Sets label to "Runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "value": "RUNNING", | Configuration field | Sets value to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "detail": "Robot: No data on /low_state: robot not reachable on this network?", | Configuration field | Sets detail to "Robot: No data on /low_state: robot not reachable on this network?",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "key": "connection", | Configuration field | Sets key to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Connection", | Configuration field | Sets label to "Connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "status": "WARNING", | Configuration field | Sets status to "WARNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "value": "OFFLINE", | Configuration field | Sets value to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "detail": "ROS 2: CONNECTED; Robot: OFFLINE", | Configuration field | Sets detail to "ROS 2: CONNECTED; Robot: OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Telemetry freshness", | Configuration field | Sets label to "Telemetry freshness",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "detail": "Nothing received yet", | Configuration field | Sets detail to "Nothing received yet",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "physical_execution": { | Configuration field | Sets physical_execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "key": "physical_execution", | Configuration field | Sets key to "physical_execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "label": "Physical execution", | Configuration field | Sets label to "Physical execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "value": "denied", | Configuration field | Sets value to "denied",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, command path connected, robot-specific prerequisites met, hardware acceptance complete", | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, command path connected, robot-specific prereq…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "physical_prerequisites": [ | Configuration field | Sets physical_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "label": "Robot has a hardware adapter", | Configuration field | Sets label to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "label": "Hardware backend configured", | Configuration field | Sets label to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy", | Configuration field | Sets detail to "no Booster RPC service is configured for this process; physical execution is disabled by policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "label": "Physical execution policy enabled", | Configuration field | Sets label to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "label": "Robot is the active robot", | Configuration field | Sets label to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "label": "No robot switch in progress", | Configuration field | Sets label to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted", | Configuration field | Sets detail to "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "label": "Runtime running", | Configuration field | Sets label to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted", | Configuration field | Sets detail to "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "label": "Command path connected", | Configuration field | Sets label to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "detail": "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted", | Configuration field | Sets detail to "physical motion refused: booster_t2 is OFFLINE; only STOP is accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "label": "Telemetry fresh", | Configuration field | Sets label to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "detail": "not evaluated: an earlier check refused", | Configuration field | Sets detail to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "label": "Motions capability available", | Configuration field | Sets label to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "label": "Robot-specific prerequisites met", | Configuration field | Sets label to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | "hardware_acceptance": { | Configuration field | Sets hardware_acceptance to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "key": "hardware_acceptance", | Configuration field | Sets key to "hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "label": "Hardware acceptance", | Configuration field | Sets label to "Hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "value": "NOT_ACCEPTED", | Configuration field | Sets value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment", | Configuration field | Sets detail to "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environmen…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | "robot_prerequisites": [ | Configuration field | Sets robot_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | "key": "action_interface", | Configuration field | Sets key to "action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "label": "Booster action interface loaded", | Configuration field | Sets label to "Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | "key": "port_physical_gate", | Configuration field | Sets key to "port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "label": "Booster action port physical switch", | Configuration field | Sets label to "Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "detail": "The port is built with physical execution off", | Configuration field | Sets detail to "The port is built with physical execution off",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "robot_reported": [ | Configuration field | Sets robot_reported to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | "key": "fall_state", | Configuration field | Sets key to "fall_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "label": "Fall state", | Configuration field | Sets label to "Fall state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "detail": "No report on /fall_down", | Configuration field | Sets detail to "No report on /fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | "key": "robot_mode", | Configuration field | Sets key to "robot_mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "label": "Robot mode", | Configuration field | Sets label to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "detail": "No current report on /robot_states", | Configuration field | Sets detail to "No current report on /robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | "key": "teleop_core", | Configuration field | Sets key to "teleop_core",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "label": "Teleop core status", | Configuration field | Sets label to "Teleop core status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "detail": "No current teleop core status", | Configuration field | Sets detail to "No current teleop core status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | "key": "application_state", | Configuration field | Sets key to "application_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "label": "Application state", | Configuration field | Sets label to "Application state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "detail": "No current bridge status", | Configuration field | Sets detail to "No current bridge status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | "hazardous_actions": [ | Configuration field | Sets hazardous_actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "label": "Damping", | Configuration field | Sets label to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "hazard": "Motors go limp: the robot may fall unless supported", | Configuration field | Sets hazard to "Motors go limp: the robot may fall unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | "action_id": "lie_down", | Configuration field | Sets action_id to "lie_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "label": "Lie Down", | Configuration field | Sets label to "Lie Down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | "action_id": "dance_bow_and_arrow", | Configuration field | Sets action_id to "dance_bow_and_arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "label": "Bow and Arrow", | Configuration field | Sets label to "Bow and Arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | "action_id": "dance_charleston", | Configuration field | Sets action_id to "dance_charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "label": "Charleston", | Configuration field | Sets label to "Charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 | "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only", | Configuration field | Sets hazardous_actions_detail to "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "code": "ROS_TRANSPORT", | Configuration field | Sets code to "ROS_TRANSPORT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "message": "No bridge status received", | Configuration field | Sets message to "No bridge status received",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "code": "ROS_TRANSPORT", | Configuration field | Sets code to "ROS_TRANSPORT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "message": "No teleop status received", | Configuration field | Sets message to "No teleop status received",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "code": "ROBOT_STATE", | Configuration field | Sets code to "ROBOT_STATE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "message": "No data on /low_state: robot not reachable on this network?", | Configuration field | Sets message to "No data on /low_state: robot not reachable on this network?",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "subsystem": "robot", | Configuration field | Sets subsystem to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "source": "ROBOT" | Configuration field | Sets source to "ROBOT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "code": "COMMANDS_UNAVAILABLE", | Configuration field | Sets code to "COMMANDS_UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "message": "Commands unavailable: movement command refused: booster_t2 is OFFLINE; only STOP is accepted", | Configuration field | Sets message to "Commands unavailable: movement command refused: booster_t2 is OFFLINE; only STOP is accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "subsystem": "commands", | Configuration field | Sets subsystem to "commands",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9da75daa8c8b4f"></a>

#### 10.673 Booster_T2/dashboard/frontend/src/test/fixtures/safety_unitree_no_runtime.json

- Package and format — · json · test/development. 382 lines.
- Role safety unitree no runtime — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1791063217400.5474,
    4    "name": "Unitree R1",
    5    "observation_only": true,
    6    "summary": {
    7      "movement_commands": "DENIED",
    8      "stop_command": "DENIED",
    9      "physical_execution": "DENIED",
   10      "hardware_acceptance": "NOT_ACCEPTED",
   11      "unknown_facts": 7,
   12      "warnings": 0,
   13      "faults": 0,
   14      "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority."
   15    },
   16    "command_permissions": [
   17      {
   18        "key": "command_movement",
   19        "label": "Movement commands (teleop motion, physical motions)",
   20        "source": "POLICY",
   21        "status": "DENIED",
   22        "value": "commands_disabled",
   23        "detail": "Unitree R1 is not the active robot; its commands are refused",
   24        "freshness": null,
   25        "simulated": false
   26      },
   27      {
   28        "key": "command_stop",
   29        "label": "Teleop STOP",
   30        "source": "POLICY",
   31        "status": "DENIED",
   32        "value": "commands_disabled",
   33        "detail": "Unitree R1 is not the active robot; its commands are refused",
   34        "freshness": null,
   35        "simulated": false
   36      },
   37      {
   38        "key": "command_software",
   39        "label": "Software-only requests (dry run, simulation)",
   40        "source": "POLICY",
   41        "status": "DENIED",
   42        "value": "commands_disabled",
   43        "detail": "Unitree R1 is not the active robot; its commands are refused",
   44        "freshness": null,
   45        "simulated": false
   46      }
   47    ],
   48    "stop": {
   49      "key": "stop_semantics",
   50      "label": "STOP semantics",
   51      "source": "POLICY",
   52      "status": "INFO",
   53      "value": "teleop stop",
   54      "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.",
   55      "freshness": null,
   56      "simulated": false
   57    },
   58    "connection": [
   59      {
   60        "key": "runtime_state",
   61        "label": "Runtime",
   62        "source": "RUNTIME",
   63        "status": "INFO",
   64        "value": "UNAVAILABLE",
   65        "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
   66        "freshness": null,
   67        "simulated": false
   68      },
   69      {
   70        "key": "connection",
   71        "label": "Connection",
   72        "source": "RUNTIME",
   73        "status": "INFO",
   74        "value": "OFFLINE",
   75        "detail": "R1 runtime: OFFLINE; DDS: OFFLINE",
   76        "freshness": null,
   77        "simulated": false
   78      },
   79      {
   80        "key": "telemetry",
   81        "label": "Telemetry freshness",
   82        "source": "UNAVAILABLE",
   83        "status": "UNKNOWN",
   84        "value": null,
   85        "detail": "No telemetry source in this backend",
   86        "freshness": null,
   87        "simulated": false
   88      }
   89    ],
   90    "physical_execution": {
   91      "key": "physical_execution",
   92      "label": "Physical execution",
   93      "source": "POLICY",
   94      "status": "DENIED",
   95      "value": "denied",
   96      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete",
   97      "freshness": null,
   98      "simulated": false
   99    },
  100    "physical_prerequisites": [
  101      {
  102        "key": "supports_physical",
  103        "label": "Robot has a hardware adapter",
  104        "source": "RUNTIME",
  105        "status": "MET",
  106        "value": "yes",
  107        "detail": "",
  108        "freshness": null,
  109        "simulated": false
  110      },
  111      {
  112        "key": "backend_configured",
  113        "label": "Hardware backend configured",
  114        "source": "RUNTIME",
  115        "status": "NOT_MET",
  116        "value": "no",
  117        "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  118        "freshness": null,
  119        "simulated": false
  120      },
  121      {
  122        "key": "policy_enabled",
  123        "label": "Physical execution policy enabled",
  124        "source": "POLICY",
  125        "status": "NOT_MET",
  126        "value": "no",
  127        "detail": "",
  128        "freshness": null,
  129        "simulated": false
  130      },
  131      {
  132        "key": "target_active",
  133        "label": "Robot is the active robot",
  134        "source": "RUNTIME",
  135        "status": "NOT_MET",
  136        "value": "no",
  137        "detail": "",
  138        "freshness": null,
  139        "simulated": false
  140      },
  141      {
  142        "key": "not_switching",
  143        "label": "No robot switch in progress",
  144        "source": "RUNTIME",
  145        "status": "MET",
  146        "value": "yes",
  147        "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED",
  148        "freshness": null,
  149        "simulated": false
  150      },
  151      {
  152        "key": "runtime_ready",
  153        "label": "Runtime running",
  154        "source": "RUNTIME",
  155        "status": "NOT_MET",
  156        "value": "no",
  157        "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED",
  158        "freshness": null,
  159        "simulated": false
  160      },
  161      {
  162        "key": "link_connected",
  163        "label": "Command path connected",
  164        "source": "UNAVAILABLE",
  165        "status": "UNKNOWN",
  166        "value": null,
  167        "detail": "not evaluated: an earlier check refused",
  168        "freshness": null,
  169        "simulated": false
  170      },
  171      {
  172        "key": "telemetry_fresh",
  173        "label": "Telemetry fresh",
  174        "source": "UNAVAILABLE",
  175        "status": "UNKNOWN",
  176        "value": null,
  177        "detail": "not evaluated: an earlier check refused",
  178        "freshness": null,
  179        "simulated": false
  180      },
  181      {
  182        "key": "capability_available",
  183        "label": "Motions capability available",
  184        "source": "RUNTIME",
  185        "status": "MET",
  186        "value": "yes",
  187        "detail": "",
  188        "freshness": null,
  189        "simulated": false
  190      },
  191      {
  192        "key": "robot_prerequisites_met",
  193        "label": "Robot-specific prerequisites met",
  194        "source": "RUNTIME",
  195        "status": "NOT_MET",
  196        "value": "no",
  197        "detail": "",
  198        "freshness": null,
  199        "simulated": false
  200      }
  201    ],
  202    "hardware_acceptance": {
  203      "key": "hardware_acceptance",
  204      "label": "Hardware acceptance",
  205      "source": "POLICY",
  206      "status": "NOT_MET",
  207      "value": "NOT_ACCEPTED",
  208      "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment",
  209      "freshness": null,
  210      "simulated": false
  211    },
  212    "robot_prerequisites": [
  213      {
  214        "key": "commands_enabled",
  215        "label": "R1 commands enabled",
  216        "source": "POLICY",
  217        "status": "NOT_MET",
  218        "value": "no",
  219        "detail": "adapter command_execution_enabled (off in the registry)",
  220        "freshness": null,
  221        "simulated": false
  222      },
  223      {
  224        "key": "runtime_loaded",
  225        "label": "R1Robot runtime loaded",
  226        "source": "RUNTIME",
  227        "status": "NOT_MET",
  228        "value": "no",
  229        "detail": "",
  230        "freshness": null,
  231        "simulated": false
  232      },
  233      {
  234        "key": "initialized",
  235        "label": "R1 command client initialized",
  236        "source": "UNAVAILABLE",
  237        "status": "UNKNOWN",
  238        "value": null,
  239        "detail": "unknown: runtime not loaded",
  240        "freshness": null,
  241        "simulated": false
  242      },
  243      {
  244        "key": "armed",
  245        "label": "R1 command session armed",
  246        "source": "UNAVAILABLE",
  247        "status": "UNKNOWN",
  248        "value": null,
  249        "detail": "unknown: runtime not loaded",
  250        "freshness": null,
  251        "simulated": false
  252      },
  253      {
  254        "key": "dds_owned",
  255        "label": "DDS owned by this process",
  256        "source": "RUNTIME",
  257        "status": "NOT_MET",
  258        "value": "no",
  259        "detail": "",
  260        "freshness": null,
  261        "simulated": false
  262      }
  263    ],
  264    "robot_reported": [
  265      {
  266        "key": "robot_safety_state",
  267        "label": "Robot-reported safety state",
  268        "source": "UNAVAILABLE",
  269        "status": "UNKNOWN",
  270        "value": null,
  271        "detail": "The R1 runtime exposes no robot safety state (no fall or fault report)",
  272        "freshness": null,
  273        "simulated": false
  274      },
  275      {
  276        "key": "r1_session",
  277        "label": "R1 command session",
  278        "source": "UNAVAILABLE",
  279        "status": "UNKNOWN",
  280        "value": null,
  281        "detail": "R1Robot runtime not loaded in this backend process",
  282        "freshness": null,
  283        "simulated": false
  284      }
  285    ],
  286    "hazardous_actions": [
  287      {
  288        "action_id": "zero_torque",
  289        "label": "Zero Torque",
  290        "hazard": "No motor torque: the robot falls unless supported",
  291        "protected": true,
  292        "modes": [
  293          "dry_run"
  294        ],
  295        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  296      },
  297      {
  298        "action_id": "damp",
  299        "label": "Damp",
  300        "hazard": "Damped joints: the robot may sag or fall",
  301        "protected": true,
  302        "modes": [
  303          "dry_run"
  304        ],
  305        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  306      },
  307      {
  308        "action_id": "stance",
  309        "label": "Stance",
  310        "hazard": "Whole-body motion: clear space around the robot",
  311        "protected": false,
  312        "modes": [
  313          "dry_run",
  314          "simulate"
  315        ],
  316        "detail": ""
  317      },
  318      {
  319        "action_id": "start",
  320        "label": "Start",
  321        "hazard": "Whole-body motion: clear space around the robot",
  322        "protected": false,
  323        "modes": [
  324          "dry_run",
  325          "simulate"
  326        ],
  327        "detail": ""
  328      },
  329      {
  330        "action_id": "lie_to_stand",
  331        "label": "Lie to Stand",
  332        "hazard": "Whole-body motion: clear space around the robot",
  333        "protected": false,
  334        "modes": [
  335          "dry_run",
  336          "simulate"
  337        ],
  338        "detail": ""
  339      },
  340      {
  341        "action_id": "stand_to_lie",
  342        "label": "Stand to Lie",
  343        "hazard": "The robot lowers itself to the ground",
  344        "protected": true,
  345        "modes": [
  346          "dry_run"
  347        ],
  348        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  349      }
  350    ],
  351    "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",
  352    "issues": [
  353      {
  354        "severity": "INFO",
  355        "code": "INTERFACE_NOT_CONFIGURED",
  356        "message": "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  357        "subsystem": "runtime",
  358        "source": "RUNTIME"
  359      },
  360      {
  361        "severity": "INFO",
  362        "code": "RUNTIME_NOT_LOADED",
  363        "message": "R1Robot runtime not loaded in this backend process",
  364        "subsystem": "runtime",
  365        "source": "RUNTIME"
  366      },
  367      {
  368        "severity": "INFO",
  369        "code": "CAPABILITY_INTEGRATION_PENDING",
  370        "message": "Not integrated in the dashboard yet: telemetry, teleop",
  371        "subsystem": "capabilities",
  372        "source": "RUNTIME"
  373      },
  374      {
  375        "severity": "INFO",
  376        "code": "CAPABILITY_TEST_LATER",
  377        "message": "Implemented, hardware test later: motions, sensors",
  378        "subsystem": "capabilities",
  379        "source": "RUNTIME"
  380      }
  381    ]
  382  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791063217400.5474, | Configuration field | Sets server_time to 1791063217400.5474,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Unitree R1", | Configuration field | Sets name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "observation_only": true, | Configuration field | Sets observation_only to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "summary": { | Configuration field | Sets summary to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "movement_commands": "DENIED", | Configuration field | Sets movement_commands to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "stop_command": "DENIED", | Configuration field | Sets stop_command to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": "DENIED", | Configuration field | Sets physical_execution to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "unknown_facts": 7, | Configuration field | Sets unknown_facts to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "warnings": 0, | Configuration field | Sets warnings to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "faults": 0, | Configuration field | Sets faults to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority." | Configuration field | Sets statement to "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "key": "command_movement", | Configuration field | Sets key to "command_movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "label": "Movement commands (teleop motion, physical motions)", | Configuration field | Sets label to "Movement commands (teleop motion, physical motions)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "key": "command_stop", | Configuration field | Sets key to "command_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "label": "Teleop STOP", | Configuration field | Sets label to "Teleop STOP",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "command_software", | Configuration field | Sets key to "command_software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "Software-only requests (dry run, simulation)", | Configuration field | Sets label to "Software-only requests (dry run, simulation)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "stop": { | Configuration field | Sets stop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "key": "stop_semantics", | Configuration field | Sets key to "stop_semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "label": "STOP semantics", | Configuration field | Sets label to "STOP semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "value": "teleop stop", | Configuration field | Sets value to "teleop stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.", | Configuration field | Sets detail to "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switchi…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | "connection": [ | Configuration field | Sets connection to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "key": "runtime_state", | Configuration field | Sets key to "runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "label": "Runtime", | Configuration field | Sets label to "Runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "value": "UNAVAILABLE", | Configuration field | Sets value to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "key": "connection", | Configuration field | Sets key to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Connection", | Configuration field | Sets label to "Connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "value": "OFFLINE", | Configuration field | Sets value to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "detail": "R1 runtime: OFFLINE; DDS: OFFLINE", | Configuration field | Sets detail to "R1 runtime: OFFLINE; DDS: OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Telemetry freshness", | Configuration field | Sets label to "Telemetry freshness",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "detail": "No telemetry source in this backend", | Configuration field | Sets detail to "No telemetry source in this backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "physical_execution": { | Configuration field | Sets physical_execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "key": "physical_execution", | Configuration field | Sets key to "physical_execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "label": "Physical execution", | Configuration field | Sets label to "Physical execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "value": "denied", | Configuration field | Sets value to "denied",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete", | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, r…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "physical_prerequisites": [ | Configuration field | Sets physical_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "label": "Robot has a hardware adapter", | Configuration field | Sets label to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "label": "Hardware backend configured", | Configuration field | Sets label to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "label": "Physical execution policy enabled", | Configuration field | Sets label to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "label": "Robot is the active robot", | Configuration field | Sets label to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "label": "No robot switch in progress", | Configuration field | Sets label to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "label": "Runtime running", | Configuration field | Sets label to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "label": "Command path connected", | Configuration field | Sets label to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "detail": "not evaluated: an earlier check refused", | Configuration field | Sets detail to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "label": "Telemetry fresh", | Configuration field | Sets label to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "detail": "not evaluated: an earlier check refused", | Configuration field | Sets detail to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "label": "Motions capability available", | Configuration field | Sets label to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "label": "Robot-specific prerequisites met", | Configuration field | Sets label to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | "hardware_acceptance": { | Configuration field | Sets hardware_acceptance to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "key": "hardware_acceptance", | Configuration field | Sets key to "hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "label": "Hardware acceptance", | Configuration field | Sets label to "Hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "value": "NOT_ACCEPTED", | Configuration field | Sets value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment", | Configuration field | Sets detail to "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environmen…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | "robot_prerequisites": [ | Configuration field | Sets robot_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | "key": "commands_enabled", | Configuration field | Sets key to "commands_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "label": "R1 commands enabled", | Configuration field | Sets label to "R1 commands enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "detail": "adapter command_execution_enabled (off in the registry)", | Configuration field | Sets detail to "adapter command_execution_enabled (off in the registry)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | "key": "runtime_loaded", | Configuration field | Sets key to "runtime_loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "label": "R1Robot runtime loaded", | Configuration field | Sets label to "R1Robot runtime loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "key": "initialized", | Configuration field | Sets key to "initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "label": "R1 command client initialized", | Configuration field | Sets label to "R1 command client initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "detail": "unknown: runtime not loaded", | Configuration field | Sets detail to "unknown: runtime not loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | "key": "armed", | Configuration field | Sets key to "armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "label": "R1 command session armed", | Configuration field | Sets label to "R1 command session armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "detail": "unknown: runtime not loaded", | Configuration field | Sets detail to "unknown: runtime not loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "key": "dds_owned", | Configuration field | Sets key to "dds_owned",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "label": "DDS owned by this process", | Configuration field | Sets label to "DDS owned by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | "robot_reported": [ | Configuration field | Sets robot_reported to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | "key": "robot_safety_state", | Configuration field | Sets key to "robot_safety_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "label": "Robot-reported safety state", | Configuration field | Sets label to "Robot-reported safety state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "detail": "The R1 runtime exposes no robot safety state (no fall or fault report)", | Configuration field | Sets detail to "The R1 runtime exposes no robot safety state (no fall or fault report)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | "key": "r1_session", | Configuration field | Sets key to "r1_session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "label": "R1 command session", | Configuration field | Sets label to "R1 command session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "detail": "R1Robot runtime not loaded in this backend process", | Configuration field | Sets detail to "R1Robot runtime not loaded in this backend process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | "hazardous_actions": [ | Configuration field | Sets hazardous_actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | "action_id": "zero_torque", | Configuration field | Sets action_id to "zero_torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "label": "Zero Torque", | Configuration field | Sets label to "Zero Torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "hazard": "No motor torque: the robot falls unless supported", | Configuration field | Sets hazard to "No motor torque: the robot falls unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | "action_id": "damp", | Configuration field | Sets action_id to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "label": "Damp", | Configuration field | Sets label to "Damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "hazard": "Damped joints: the robot may sag or fall", | Configuration field | Sets hazard to "Damped joints: the robot may sag or fall",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "action_id": "stance", | Configuration field | Sets action_id to "stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "label": "Stance", | Configuration field | Sets label to "Stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | "action_id": "start", | Configuration field | Sets action_id to "start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "label": "Start", | Configuration field | Sets label to "Start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | "action_id": "lie_to_stand", | Configuration field | Sets action_id to "lie_to_stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "label": "Lie to Stand", | Configuration field | Sets label to "Lie to Stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | "action_id": "stand_to_lie", | Configuration field | Sets action_id to "stand_to_lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "label": "Stand to Lie", | Configuration field | Sets label to "Stand to Lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "hazard": "The robot lowers itself to the ground", | Configuration field | Sets hazard to "The robot lowers itself to the ground",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only", | Configuration field | Sets hazardous_actions_detail to "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "code": "INTERFACE_NOT_CONFIGURED", | Configuration field | Sets code to "INTERFACE_NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "message": "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets message to "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "code": "RUNTIME_NOT_LOADED", | Configuration field | Sets code to "RUNTIME_NOT_LOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "message": "R1Robot runtime not loaded in this backend process", | Configuration field | Sets message to "R1Robot runtime not loaded in this backend process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "code": "CAPABILITY_INTEGRATION_PENDING", | Configuration field | Sets code to "CAPABILITY_INTEGRATION_PENDING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "message": "Not integrated in the dashboard yet: telemetry, teleop", | Configuration field | Sets message to "Not integrated in the dashboard yet: telemetry, teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "code": "CAPABILITY_TEST_LATER", | Configuration field | Sets code to "CAPABILITY_TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "message": "Implemented, hardware test later: motions, sensors", | Configuration field | Sets message to "Implemented, hardware test later: motions, sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 382 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d3f8f77e5ee269"></a>

#### 10.674 Booster_T2/dashboard/frontend/src/test/fixtures/safety_unitree_unarmed.json

- Package and format — · json · test/development. 392 lines.
- Role safety unitree unarmed — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1791063217675.4775,
    4    "name": "Unitree R1",
    5    "observation_only": true,
    6    "summary": {
    7      "movement_commands": "DENIED",
    8      "stop_command": "DENIED",
    9      "physical_execution": "DENIED",
   10      "hardware_acceptance": "NOT_ACCEPTED",
   11      "unknown_facts": 4,
   12      "warnings": 0,
   13      "faults": 0,
   14      "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority."
   15    },
   16    "command_permissions": [
   17      {
   18        "key": "command_movement",
   19        "label": "Movement commands (teleop motion, physical motions)",
   20        "source": "POLICY",
   21        "status": "DENIED",
   22        "value": "commands_disabled",
   23        "detail": "Unitree R1 is not the active robot; its commands are refused",
   24        "freshness": null,
   25        "simulated": false
   26      },
   27      {
   28        "key": "command_stop",
   29        "label": "Teleop STOP",
   30        "source": "POLICY",
   31        "status": "DENIED",
   32        "value": "commands_disabled",
   33        "detail": "Unitree R1 is not the active robot; its commands are refused",
   34        "freshness": null,
   35        "simulated": false
   36      },
   37      {
   38        "key": "command_software",
   39        "label": "Software-only requests (dry run, simulation)",
   40        "source": "POLICY",
   41        "status": "DENIED",
   42        "value": "commands_disabled",
   43        "detail": "Unitree R1 is not the active robot; its commands are refused",
   44        "freshness": null,
   45        "simulated": false
   46      }
   47    ],
   48    "stop": {
   49      "key": "stop_semantics",
   50      "label": "STOP semantics",
   51      "source": "POLICY",
   52      "status": "INFO",
   53      "value": "teleop stop",
   54      "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.",
   55      "freshness": null,
   56      "simulated": false
   57    },
   58    "connection": [
   59      {
   60        "key": "runtime_state",
   61        "label": "Runtime",
   62        "source": "RUNTIME",
   63        "status": "INFO",
   64        "value": "LOADED",
   65        "detail": "R1Robot runtime loaded (interface r1test0, DDS owned by this process)",
   66        "freshness": null,
   67        "simulated": false
   68      },
   69      {
   70        "key": "connection",
   71        "label": "Connection",
   72        "source": "RUNTIME",
   73        "status": "INFO",
   74        "value": "OFFLINE",
   75        "detail": "R1 runtime: OFFLINE; DDS: OFFLINE",
   76        "freshness": null,
   77        "simulated": false
   78      },
   79      {
   80        "key": "telemetry",
   81        "label": "Telemetry freshness",
   82        "source": "UNAVAILABLE",
   83        "status": "UNKNOWN",
   84        "value": null,
   85        "detail": "No telemetry source in this backend",
   86        "freshness": null,
   87        "simulated": false
   88      }
   89    ],
   90    "physical_execution": {
   91      "key": "physical_execution",
   92      "label": "Physical execution",
   93      "source": "POLICY",
   94      "status": "DENIED",
   95      "value": "denied",
   96      "detail": "Physical execution disabled: physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete",
   97      "freshness": null,
   98      "simulated": false
   99    },
  100    "physical_prerequisites": [
  101      {
  102        "key": "supports_physical",
  103        "label": "Robot has a hardware adapter",
  104        "source": "RUNTIME",
  105        "status": "MET",
  106        "value": "yes",
  107        "detail": "",
  108        "freshness": null,
  109        "simulated": false
  110      },
  111      {
  112        "key": "backend_configured",
  113        "label": "Hardware backend configured",
  114        "source": "RUNTIME",
  115        "status": "MET",
  116        "value": "yes",
  117        "detail": "DDS owned by this process",
  118        "freshness": null,
  119        "simulated": false
  120      },
  121      {
  122        "key": "policy_enabled",
  123        "label": "Physical execution policy enabled",
  124        "source": "POLICY",
  125        "status": "NOT_MET",
  126        "value": "no",
  127        "detail": "",
  128        "freshness": null,
  129        "simulated": false
  130      },
  131      {
  132        "key": "target_active",
  133        "label": "Robot is the active robot",
  134        "source": "RUNTIME",
  135        "status": "NOT_MET",
  136        "value": "no",
  137        "detail": "",
  138        "freshness": null,
  139        "simulated": false
  140      },
  141      {
  142        "key": "not_switching",
  143        "label": "No robot switch in progress",
  144        "source": "RUNTIME",
  145        "status": "MET",
  146        "value": "yes",
  147        "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED",
  148        "freshness": null,
  149        "simulated": false
  150      },
  151      {
  152        "key": "runtime_ready",
  153        "label": "Runtime running",
  154        "source": "RUNTIME",
  155        "status": "NOT_MET",
  156        "value": "no",
  157        "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED",
  158        "freshness": null,
  159        "simulated": false
  160      },
  161      {
  162        "key": "link_connected",
  163        "label": "Command path connected",
  164        "source": "UNAVAILABLE",
  165        "status": "UNKNOWN",
  166        "value": null,
  167        "detail": "not evaluated: an earlier check refused",
  168        "freshness": null,
  169        "simulated": false
  170      },
  171      {
  172        "key": "telemetry_fresh",
  173        "label": "Telemetry fresh",
  174        "source": "UNAVAILABLE",
  175        "status": "UNKNOWN",
  176        "value": null,
  177        "detail": "not evaluated: an earlier check refused",
  178        "freshness": null,
  179        "simulated": false
  180      },
  181      {
  182        "key": "capability_available",
  183        "label": "Motions capability available",
  184        "source": "RUNTIME",
  185        "status": "MET",
  186        "value": "yes",
  187        "detail": "",
  188        "freshness": null,
  189        "simulated": false
  190      },
  191      {
  192        "key": "robot_prerequisites_met",
  193        "label": "Robot-specific prerequisites met",
  194        "source": "RUNTIME",
  195        "status": "NOT_MET",
  196        "value": "no",
  197        "detail": "",
  198        "freshness": null,
  199        "simulated": false
  200      }
  201    ],
  202    "hardware_acceptance": {
  203      "key": "hardware_acceptance",
  204      "label": "Hardware acceptance",
  205      "source": "POLICY",
  206      "status": "NOT_MET",
  207      "value": "NOT_ACCEPTED",
  208      "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment",
  209      "freshness": null,
  210      "simulated": false
  211    },
  212    "robot_prerequisites": [
  213      {
  214        "key": "commands_enabled",
  215        "label": "R1 commands enabled",
  216        "source": "POLICY",
  217        "status": "NOT_MET",
  218        "value": "no",
  219        "detail": "adapter command_execution_enabled (off in the registry)",
  220        "freshness": null,
  221        "simulated": false
  222      },
  223      {
  224        "key": "runtime_loaded",
  225        "label": "R1Robot runtime loaded",
  226        "source": "RUNTIME",
  227        "status": "MET",
  228        "value": "yes",
  229        "detail": "",
  230        "freshness": null,
  231        "simulated": false
  232      },
  233      {
  234        "key": "initialized",
  235        "label": "R1 command client initialized",
  236        "source": "RUNTIME",
  237        "status": "MET",
  238        "value": "yes",
  239        "detail": "from the loaded runtime",
  240        "freshness": null,
  241        "simulated": false
  242      },
  243      {
  244        "key": "armed",
  245        "label": "R1 command session armed",
  246        "source": "RUNTIME",
  247        "status": "NOT_MET",
  248        "value": "no",
  249        "detail": "from the loaded runtime",
  250        "freshness": null,
  251        "simulated": false
  252      },
  253      {
  254        "key": "dds_owned",
  255        "label": "DDS owned by this process",
  256        "source": "RUNTIME",
  257        "status": "MET",
  258        "value": "yes",
  259        "detail": "",
  260        "freshness": null,
  261        "simulated": false
  262      }
  263    ],
  264    "robot_reported": [
  265      {
  266        "key": "robot_safety_state",
  267        "label": "Robot-reported safety state",
  268        "source": "UNAVAILABLE",
  269        "status": "UNKNOWN",
  270        "value": null,
  271        "detail": "The R1 runtime exposes no robot safety state (no fall or fault report)",
  272        "freshness": null,
  273        "simulated": false
  274      },
  275      {
  276        "key": "r1_posture",
  277        "label": "Requested posture",
  278        "source": "RUNTIME",
  279        "status": "INFO",
  280        "value": "damp",
  281        "detail": "R1CommandManager record: requested, not physically confirmed",
  282        "freshness": null,
  283        "simulated": false
  284      },
  285      {
  286        "key": "r1_last_error",
  287        "label": "Last command error",
  288        "source": "RUNTIME",
  289        "status": "OK",
  290        "value": "none",
  291        "detail": "R1CommandManager: last command none",
  292        "freshness": null,
  293        "simulated": false
  294      }
  295    ],
  296    "hazardous_actions": [
  297      {
  298        "action_id": "zero_torque",
  299        "label": "Zero Torque",
  300        "hazard": "No motor torque: the robot falls unless supported",
  301        "protected": true,
  302        "modes": [
  303          "dry_run"
  304        ],
  305        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  306      },
  307      {
  308        "action_id": "damp",
  309        "label": "Damp",
  310        "hazard": "Damped joints: the robot may sag or fall",
  311        "protected": true,
  312        "modes": [
  313          "dry_run"
  314        ],
  315        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  316      },
  317      {
  318        "action_id": "stance",
  319        "label": "Stance",
  320        "hazard": "Whole-body motion: clear space around the robot",
  321        "protected": false,
  322        "modes": [
  323          "dry_run",
  324          "simulate"
  325        ],
  326        "detail": ""
  327      },
  328      {
  329        "action_id": "start",
  330        "label": "Start",
  331        "hazard": "Whole-body motion: clear space around the robot",
  332        "protected": false,
  333        "modes": [
  334          "dry_run",
  335          "simulate"
  336        ],
  337        "detail": ""
  338      },
  339      {
  340        "action_id": "lie_to_stand",
  341        "label": "Lie to Stand",
  342        "hazard": "Whole-body motion: clear space around the robot",
  343        "protected": false,
  344        "modes": [
  345          "dry_run",
  346          "simulate"
  347        ],
  348        "detail": ""
  349      },
  350      {
  351        "action_id": "stand_to_lie",
  352        "label": "Stand to Lie",
  353        "hazard": "The robot lowers itself to the ground",
  354        "protected": true,
  355        "modes": [
  356          "dry_run"
  357        ],
  358        "detail": "Protected: may drop the robot. Dry run only until operator protection exists."
  359      }
  360    ],
  361    "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",
  362    "issues": [
  363      {
  364        "severity": "INFO",
  365        "code": "PHYSICAL_TEST_LATER",
  366        "message": "R1 state reception is implemented; hardware test later",
  367        "subsystem": "runtime",
  368        "source": "RUNTIME"
  369      },
  370      {
  371        "severity": "INFO",
  372        "code": "RUNTIME_NOT_RELEASABLE",
  373        "message": "Runtime cannot be released in this process: R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: this backend process keeps them until it exits",
  374        "subsystem": "runtime",
  375        "source": "RUNTIME"
  376      },
  377      {
  378        "severity": "INFO",
  379        "code": "CAPABILITY_INTEGRATION_PENDING",
  380        "message": "Not integrated in the dashboard yet: telemetry, teleop",
  381        "subsystem": "capabilities",
  382        "source": "RUNTIME"
  383      },
  384      {
  385        "severity": "INFO",
  386        "code": "CAPABILITY_TEST_LATER",
  387        "message": "Implemented, hardware test later: motions, sensors",
  388        "subsystem": "capabilities",
  389        "source": "RUNTIME"
  390      }
  391    ]
  392  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791063217675.4775, | Configuration field | Sets server_time to 1791063217675.4775,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Unitree R1", | Configuration field | Sets name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "observation_only": true, | Configuration field | Sets observation_only to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "summary": { | Configuration field | Sets summary to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "movement_commands": "DENIED", | Configuration field | Sets movement_commands to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "stop_command": "DENIED", | Configuration field | Sets stop_command to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": "DENIED", | Configuration field | Sets physical_execution to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "unknown_facts": 4, | Configuration field | Sets unknown_facts to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "warnings": 0, | Configuration field | Sets warnings to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "faults": 0, | Configuration field | Sets faults to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "statement": "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not the robot's safety authority." | Configuration field | Sets statement to "Observation only: the dashboard presents its own policies and what the backend and the robot report. It is not a safety system and is not …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "key": "command_movement", | Configuration field | Sets key to "command_movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "label": "Movement commands (teleop motion, physical motions)", | Configuration field | Sets label to "Movement commands (teleop motion, physical motions)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "key": "command_stop", | Configuration field | Sets key to "command_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "label": "Teleop STOP", | Configuration field | Sets label to "Teleop STOP",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "command_software", | Configuration field | Sets key to "command_software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "Software-only requests (dry run, simulation)", | Configuration field | Sets label to "Software-only requests (dry run, simulation)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": "commands_disabled", | Configuration field | Sets value to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets detail to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "stop": { | Configuration field | Sets stop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "key": "stop_semantics", | Configuration field | Sets key to "stop_semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "label": "STOP semantics", | Configuration field | Sets label to "STOP semantics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "value": "teleop stop", | Configuration field | Sets value to "teleop stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "detail": "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switching or without a running runtime (Stage 21). It is not an emergency stop: the robot's own safety systems remain the authority.", | Configuration field | Sets detail to "Teleop STOP asks the robot's teleop path to stop teleop motion. Accepted in every link state while the runtime runs, refused while switchi…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | "connection": [ | Configuration field | Sets connection to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "key": "runtime_state", | Configuration field | Sets key to "runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "label": "Runtime", | Configuration field | Sets label to "Runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "value": "LOADED", | Configuration field | Sets value to "LOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "detail": "R1Robot runtime loaded (interface r1test0, DDS owned by this process)", | Configuration field | Sets detail to "R1Robot runtime loaded (interface r1test0, DDS owned by this process)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "key": "connection", | Configuration field | Sets key to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "label": "Connection", | Configuration field | Sets label to "Connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "value": "OFFLINE", | Configuration field | Sets value to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "detail": "R1 runtime: OFFLINE; DDS: OFFLINE", | Configuration field | Sets detail to "R1 runtime: OFFLINE; DDS: OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Telemetry freshness", | Configuration field | Sets label to "Telemetry freshness",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "detail": "No telemetry source in this backend", | Configuration field | Sets detail to "No telemetry source in this backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "physical_execution": { | Configuration field | Sets physical_execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "key": "physical_execution", | Configuration field | Sets key to "physical_execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "label": "Physical execution", | Configuration field | Sets label to "Physical execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "status": "DENIED", | Configuration field | Sets status to "DENIED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "value": "denied", | Configuration field | Sets value to "denied",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "detail": "Physical execution disabled: physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete", | Configuration field | Sets detail to "Physical execution disabled: physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites m…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "physical_prerequisites": [ | Configuration field | Sets physical_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "label": "Robot has a hardware adapter", | Configuration field | Sets label to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "label": "Hardware backend configured", | Configuration field | Sets label to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "detail": "DDS owned by this process", | Configuration field | Sets detail to "DDS owned by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "label": "Physical execution policy enabled", | Configuration field | Sets label to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "label": "Robot is the active robot", | Configuration field | Sets label to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "label": "No robot switch in progress", | Configuration field | Sets label to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "label": "Runtime running", | Configuration field | Sets label to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "label": "Command path connected", | Configuration field | Sets label to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "detail": "not evaluated: an earlier check refused", | Configuration field | Sets detail to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "label": "Telemetry fresh", | Configuration field | Sets label to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "detail": "not evaluated: an earlier check refused", | Configuration field | Sets detail to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "label": "Motions capability available", | Configuration field | Sets label to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "label": "Robot-specific prerequisites met", | Configuration field | Sets label to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | "hardware_acceptance": { | Configuration field | Sets hardware_acceptance to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "key": "hardware_acceptance", | Configuration field | Sets key to "hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "label": "Hardware acceptance", | Configuration field | Sets label to "Hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "value": "NOT_ACCEPTED", | Configuration field | Sets value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "detail": "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environment", | Configuration field | Sets detail to "Set only in code by a hardware-acceptance stage on the real robot (Stage 22); not changeable from the dashboard, the API or the environmen…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | "robot_prerequisites": [ | Configuration field | Sets robot_prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | "key": "commands_enabled", | Configuration field | Sets key to "commands_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "label": "R1 commands enabled", | Configuration field | Sets label to "R1 commands enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "source": "POLICY", | Configuration field | Sets source to "POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "detail": "adapter command_execution_enabled (off in the registry)", | Configuration field | Sets detail to "adapter command_execution_enabled (off in the registry)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | "key": "runtime_loaded", | Configuration field | Sets key to "runtime_loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "label": "R1Robot runtime loaded", | Configuration field | Sets label to "R1Robot runtime loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "key": "initialized", | Configuration field | Sets key to "initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "label": "R1 command client initialized", | Configuration field | Sets label to "R1 command client initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "detail": "from the loaded runtime", | Configuration field | Sets detail to "from the loaded runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | "key": "armed", | Configuration field | Sets key to "armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "label": "R1 command session armed", | Configuration field | Sets label to "R1 command session armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "status": "NOT_MET", | Configuration field | Sets status to "NOT_MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "value": "no", | Configuration field | Sets value to "no",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "detail": "from the loaded runtime", | Configuration field | Sets detail to "from the loaded runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "key": "dds_owned", | Configuration field | Sets key to "dds_owned",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "label": "DDS owned by this process", | Configuration field | Sets label to "DDS owned by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "status": "MET", | Configuration field | Sets status to "MET",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "value": "yes", | Configuration field | Sets value to "yes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "detail": "", | Configuration field | Sets detail to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | "robot_reported": [ | Configuration field | Sets robot_reported to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | "key": "robot_safety_state", | Configuration field | Sets key to "robot_safety_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "label": "Robot-reported safety state", | Configuration field | Sets label to "Robot-reported safety state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "source": "UNAVAILABLE", | Configuration field | Sets source to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "status": "UNKNOWN", | Configuration field | Sets status to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "detail": "The R1 runtime exposes no robot safety state (no fall or fault report)", | Configuration field | Sets detail to "The R1 runtime exposes no robot safety state (no fall or fault report)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | "key": "r1_posture", | Configuration field | Sets key to "r1_posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "label": "Requested posture", | Configuration field | Sets label to "Requested posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "status": "INFO", | Configuration field | Sets status to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "value": "damp", | Configuration field | Sets value to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "detail": "R1CommandManager record: requested, not physically confirmed", | Configuration field | Sets detail to "R1CommandManager record: requested, not physically confirmed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | "key": "r1_last_error", | Configuration field | Sets key to "r1_last_error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "label": "Last command error", | Configuration field | Sets label to "Last command error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "source": "RUNTIME", | Configuration field | Sets source to "RUNTIME",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "status": "OK", | Configuration field | Sets status to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "value": "none", | Configuration field | Sets value to "none",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "detail": "R1CommandManager: last command none", | Configuration field | Sets detail to "R1CommandManager: last command none",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "simulated": false | Configuration field | Sets simulated to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | "hazardous_actions": [ | Configuration field | Sets hazardous_actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | "action_id": "zero_torque", | Configuration field | Sets action_id to "zero_torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "label": "Zero Torque", | Configuration field | Sets label to "Zero Torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "hazard": "No motor torque: the robot falls unless supported", | Configuration field | Sets hazard to "No motor torque: the robot falls unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "action_id": "damp", | Configuration field | Sets action_id to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "label": "Damp", | Configuration field | Sets label to "Damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "hazard": "Damped joints: the robot may sag or fall", | Configuration field | Sets hazard to "Damped joints: the robot may sag or fall",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 | "action_id": "stance", | Configuration field | Sets action_id to "stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "label": "Stance", | Configuration field | Sets label to "Stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | "action_id": "start", | Configuration field | Sets action_id to "start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "label": "Start", | Configuration field | Sets label to "Start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | "action_id": "lie_to_stand", | Configuration field | Sets action_id to "lie_to_stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "label": "Lie to Stand", | Configuration field | Sets label to "Lie to Stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | "action_id": "stand_to_lie", | Configuration field | Sets action_id to "stand_to_lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "label": "Stand to Lie", | Configuration field | Sets label to "Stand to Lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "hazard": "The robot lowers itself to the ground", | Configuration field | Sets hazard to "The robot lowers itself to the ground",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "protected": true, | Configuration field | Sets protected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | "detail": "Protected: may drop the robot. Dry run only until operator protection exists." | Configuration field | Sets detail to "Protected: may drop the robot. Dry run only until operator protection exists.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 | "hazardous_actions_detail": "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only", | Configuration field | Sets hazardous_actions_detail to "From the robot's motion catalog (Stage 19 classification); protected actions are dry run only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 364 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "code": "PHYSICAL_TEST_LATER", | Configuration field | Sets code to "PHYSICAL_TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "message": "R1 state reception is implemented; hardware test later", | Configuration field | Sets message to "R1 state reception is implemented; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "code": "RUNTIME_NOT_RELEASABLE", | Configuration field | Sets code to "RUNTIME_NOT_RELEASABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "message": "Runtime cannot be released in this process: R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: this backend process keeps them until it exits", | Configuration field | Sets message to "Runtime cannot be released in this process: R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: t…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "code": "CAPABILITY_INTEGRATION_PENDING", | Configuration field | Sets code to "CAPABILITY_INTEGRATION_PENDING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "message": "Not integrated in the dashboard yet: telemetry, teleop", | Configuration field | Sets message to "Not integrated in the dashboard yet: telemetry, teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "code": "CAPABILITY_TEST_LATER", | Configuration field | Sets code to "CAPABILITY_TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "message": "Implemented, hardware test later: motions, sensors", | Configuration field | Sets message to "Implemented, hardware test later: motions, sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "source": "RUNTIME" | Configuration field | Sets source to "RUNTIME". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-32e98c8cdf1bf1"></a>

#### 10.675 Booster_T2/dashboard/frontend/src/test/fixtures/sensors_booster_mock.json

- Package and format — · json · test/development. 958 lines.
- Role sensors booster mock — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791062044961.5413,
    4    "capability": "supported",
    5    "origin": "MOCK",
    6    "detail": "Mock feed: simulated robot topics",
    7    "joints": {
    8      "key": "joints",
    9      "label": "Joints",
   10      "supported": true,
   11      "available": true,
   12      "state": "LIVE",
   13      "freshness": {
   14        "received": true,
   15        "last_update": 1791062044959.7095,
   16        "age_ms": 0,
   17        "stale": false,
   18        "stale_after_ms": 1000
   19      },
   20      "timestamp": 1791062044959.7095,
   21      "source": "/low_state",
   22      "origin": "MOCK",
   23      "reason": "",
   24      "devices": [],
   25      "extensions": {},
   26      "values": {
   27        "joints": [
   28          {
   29            "name": "head_yaw",
   30            "index": 0,
   31            "group": "Head",
   32            "reported": true,
   33            "position": 0.0066,
   34            "velocity": 0.0198,
   35            "effort": 0.0318,
   36            "temperature_c": 38.0,
   37            "extensions": {
   38              "lost": 0
   39            }
   40          },
   41          {
   42            "name": "head_pitch",
   43            "index": 1,
   44            "group": "Head",
   45            "reported": true,
   46            "position": 0.0453,
   47            "velocity": 0.0085,
   48            "effort": 0.3493,
   49            "temperature_c": 39.0,
   50            "extensions": {
   51              "lost": 0
   52            }
   53          },
   54          {
   55            "name": "left_shoulder_pitch",
   56            "index": 2,
   57            "group": "Left Arm",
   58            "reported": true,
   59            "position": 0.0423,
   60            "velocity": -0.0107,
   61            "effort": -0.3226,
   62            "temperature_c": 40.0,
   63            "extensions": {
   64              "lost": 0
   65            }
   66          },
   67          {
   68            "name": "left_shoulder_roll",
   69            "index": 3,
   70            "group": "Left Arm",
   71            "reported": true,
   72            "position": 0.0004,
   73            "velocity": -0.02,
   74            "effort": -0.0808,
   75            "temperature_c": 41.0,
   76            "extensions": {
   77              "lost": 0
   78            }
   79          },
   80          {
   81            "name": "left_elbow_pitch",
   82            "index": 4,
   83            "group": "Left Arm",
   84            "reported": true,
   85            "position": -0.0418,
   86            "velocity": -0.011,
   87            "effort": 0.3899,
   88            "temperature_c": 42.0,
   89            "extensions": {
   90              "lost": 0
   91            }
   92          },
   93          {
   94            "name": "left_elbow_yaw",
   95            "index": 5,
   96            "group": "Left Arm",
   97            "reported": true,
   98            "position": -0.0456,
   99            "velocity": 0.0082,
  100            "effort": -0.2436,
  101            "temperature_c": 43.0,
  102            "extensions": {
  103              "lost": 0
  104            }
  105          },
  106          {
  107            "name": "left_wrist_pitch",
  108            "index": 6,
  109            "group": "Left Arm",
  110            "reported": true,
  111            "position": -0.0075,
  112            "velocity": 0.0198,
  113            "effort": -0.1871,
  114            "temperature_c": 44.0,
  115            "extensions": {
  116              "lost": 0
  117            }
  118          },
  119          {
  120            "name": "left_wrist_yaw",
  121            "index": 7,
  122            "group": "Left Arm",
  123            "reported": true,
  124            "position": 0.0376,
  125            "velocity": 0.0132,
  126            "effort": 0.3993,
  127            "temperature_c": 38.0,
  128            "extensions": {
  129              "lost": 0
  130            }
  131          },
  132          {
  133            "name": "left_hand_roll",
  134            "index": 8,
  135            "group": "Left Arm",
  136            "reported": true,
  137            "position": 0.0481,
  138            "velocity": -0.0055,
  139            "effort": -0.1453,
  140            "temperature_c": 39.0,
  141            "extensions": {
  142              "lost": 0
  143            }
  144          },
  145          {
  146            "name": "right_shoulder_pitch",
  147            "index": 9,
  148            "group": "Right Arm",
  149            "reported": true,
  150            "position": 0.0144,
  151            "velocity": -0.0192,
  152            "effort": -0.2784,
  153            "temperature_c": 40.0,
  154            "extensions": {
  155              "lost": 0
  156            }
  157          },
  158          {
  159            "name": "right_shoulder_roll",
  160            "index": 10,
  161            "group": "Right Arm",
  162            "reported": true,
  163            "position": -0.0325,
  164            "velocity": -0.0152,
  165            "effort": 0.377,
  166            "temperature_c": 41.0,
  167            "extensions": {
  168              "lost": 0
  169            }
  170          },
  171          {
  172            "name": "right_elbow_pitch",
  173            "index": 11,
  174            "group": "Right Arm",
  175            "reported": true,
  176            "position": -0.0495,
  177            "velocity": 0.0027,
  178            "effort": -0.0354,
  179            "temperature_c": 42.0,
  180            "extensions": {
  181              "lost": 0
  182            }
  183          },
  184          {
  185            "name": "right_elbow_yaw",
  186            "index": 12,
  187            "group": "Right Arm",
  188            "reported": true,
  189            "position": -0.021,
  190            "velocity": 0.0181,
  191            "effort": -0.3476,
  192            "temperature_c": 43.0,
  193            "extensions": {
  194              "lost": 0
  195            }
  196          },
  197          {
  198            "name": "right_wrist_pitch",
  199            "index": 13,
  200            "group": "Right Arm",
  201            "reported": true,
  202            "position": 0.0268,
  203            "velocity": 0.0169,
  204            "effort": 0.3247,
  205            "temperature_c": 44.0,
  206            "extensions": {
  207              "lost": 0
  208            }
  209          },
  210          {
  211            "name": "right_wrist_yaw",
  212            "index": 14,
  213            "group": "Right Arm",
  214            "reported": true,
  215            "position": 0.05,
  216            "velocity": 0.0001,
  217            "effort": 0.0774,
  218            "temperature_c": 38.0,
  219            "extensions": {
  220              "lost": 0
  221            }
  222          },
  223          {
  224            "name": "right_hand_roll",
  225            "index": 15,
  226            "group": "Right Arm",
  227            "reported": true,
  228            "position": 0.0272,
  229            "velocity": -0.0168,
  230            "effort": -0.389,
  231            "temperature_c": 39.0,
  232            "extensions": {
  233              "lost": 0
  234            }
  235          },
  236          {
  237            "name": "waist",
  238            "index": 16,
  239            "group": "Waist",
  240            "reported": true,
  241            "position": -0.0206,
  242            "velocity": -0.0182,
  243            "effort": 0.2464,
  244            "temperature_c": 40.0,
  245            "extensions": {
  246              "lost": 0
  247            }
  248          },
  249          {
  250            "name": "left_hip_pitch",
  251            "index": 17,
  252            "group": "Left Leg",
  253            "reported": true,
  254            "position": -0.0495,
  255            "velocity": -0.0029,
  256            "effort": 0.1839,
  257            "temperature_c": 41.0,
  258            "extensions": {
  259              "lost": 0
  260            }
  261          },
  262          {
  263            "name": "left_hip_roll",
  264            "index": 18,
  265            "group": "Left Leg",
  266            "reported": true,
  267            "position": -0.0328,
  268            "velocity": 0.0151,
  269            "effort": -0.3995,
  270            "temperature_c": 42.0,
  271            "extensions": {
  272              "lost": 0
  273            }
  274          },
  275          {
  276            "name": "left_hip_yaw",
  277            "index": 19,
  278            "group": "Left Leg",
  279            "reported": true,
  280            "position": 0.014,
  281            "velocity": 0.0192,
  282            "effort": 0.1486,
  283            "temperature_c": 43.0,
  284            "extensions": {
  285              "lost": 0
  286            }
  287          },
  288          {
  289            "name": "left_knee_pitch",
  290            "index": 20,
  291            "group": "Left Leg",
  292            "reported": true,
  293            "position": 0.0479,
  294            "velocity": 0.0057,
  295            "effort": 0.2759,
  296            "temperature_c": 44.0,
  297            "extensions": {
  298              "lost": 0
  299            }
  300          },
  301          {
  302            "name": "crank_up_left",
  303            "index": 21,
  304            "group": "Left Leg",
  305            "reported": true,
  306            "position": 0.0378,
  307            "velocity": -0.0131,
  308            "effort": -0.3782,
  309            "temperature_c": 38.0,
  310            "extensions": {
  311              "lost": 0
  312            }
  313          },
  314          {
  315            "name": "crank_down_left",
  316            "index": 22,
  317            "group": "Left Leg",
  318            "reported": true,
  319            "position": -0.0071,
  320            "velocity": -0.0198,
  321            "effort": 0.0389,
  322            "temperature_c": 39.0,
  323            "extensions": {
  324              "lost": 0
  325            }
  326          },
  327          {
  328            "name": "right_hip_pitch",
  329            "index": 23,
  330            "group": "Right Leg",
  331            "reported": true,
  332            "position": -0.0455,
  333            "velocity": -0.0083,
  334            "effort": 0.3458,
  335            "temperature_c": 40.0,
  336            "extensions": {
  337              "lost": 0
  338            }
  339          },
  340          {
  341            "name": "right_hip_roll",
  342            "index": 24,
  343            "group": "Right Leg",
  344            "reported": true,
  345            "position": -0.0421,
  346            "velocity": 0.0108,
  347            "effort": -0.3267,
  348            "temperature_c": 41.0,
  349            "extensions": {
  350              "lost": 0
  351            }
  352          },
  353          {
  354            "name": "right_hip_yaw",
  355            "index": 25,
  356            "group": "Right Leg",
  357            "reported": true,
  358            "position": 0.0,
  359            "velocity": 0.02,
  360            "effort": -0.0739,
  361            "temperature_c": 42.0,
  362            "extensions": {
  363              "lost": 0
  364            }
  365          },
  366          {
  367            "name": "right_knee_pitch",
  368            "index": 26,
  369            "group": "Right Leg",
  370            "reported": true,
  371            "position": 0.0421,
  372            "velocity": 0.0108,
  373            "effort": 0.3882,
  374            "temperature_c": 43.0,
  375            "extensions": {
  376              "lost": 0
  377            }
  378          },
  379          {
  380            "name": "crank_up_right",
  381            "index": 27,
  382            "group": "Right Leg",
  383            "reported": true,
  384            "position": 0.0455,
  385            "velocity": -0.0083,
  386            "effort": -0.2492,
  387            "temperature_c": 44.0,
  388            "extensions": {
  389              "lost": 0
  390            }
  391          },
  392          {
  393            "name": "crank_down_right",
  394            "index": 28,
  395            "group": "Right Leg",
  396            "reported": true,
  397            "position": 0.0071,
  398            "velocity": -0.0198,
  399            "effort": -0.1808,
  400            "temperature_c": 38.0,
  401            "extensions": {
  402              "lost": 0
  403            }
  404          }
  405        ],
  406        "layout": "T2 (SDK JointIndexWith7DofArm)",
  407        "expected_count": 29,
  408        "units": {
  409          "position": "rad",
  410          "velocity": "rad/s",
  411          "effort": "N\u00b7m",
  412          "temperature": "\u00b0C"
  413        }
  414      }
  415    },
  416    "imu": {
  417      "key": "imu",
  418      "label": "IMU",
  419      "supported": true,
  420      "available": true,
  421      "state": "LIVE",
  422      "freshness": {
  423        "received": true,
  424        "last_update": 1791062044959.7095,
  425        "age_ms": 0,
  426        "stale": false,
  427        "stale_after_ms": 1000
  428      },
  429      "timestamp": 1791062044959.7095,
  430      "source": "/low_state",
  431      "origin": "MOCK",
  432      "reason": "",
  433      "devices": [],
  434      "extensions": {},
  435      "values": {
  436        "orientation": {
  437          "roll": 0.001980363071320386,
  438          "pitch": 0.002105632127175453,
  439          "yaw": 0.0,
  440          "unit": "rad"
  441        },
  442        "quaternion": null,
  443        "angular_velocity": {
  444          "x": 0.0014848342621669593,
  445          "y": 0.0011688965128781469,
  446          "z": 0.0,
  447          "unit": "rad/s"
  448        },
  449        "linear_acceleration": {
  450          "x": 0.007759156584692233,
  451          "y": 0.009216771249931116,
  452          "z": 9.81,
  453          "unit": "m/s\u00b2"
  454        },
  455        "frame": "body"
  456      }
  457    },
  458    "battery": {
  459      "key": "battery",
  460      "label": "Battery",
  461      "supported": true,
  462      "available": true,
  463      "state": "LIVE",
  464      "freshness": {
  465        "received": true,
  466        "last_update": 1791410931452.3213,
  467        "age_ms": 1,
  468        "stale": false,
  469        "stale_after_ms": 5000
  470      },
  471      "timestamp": 1791410931452.3213,
  472      "source": "/booster_t2/battery_state",
  473      "origin": "MOCK",
  474      "reason": "",
  475      "devices": [],
  476      "extensions": {},
  477      "values": {
  478        "percent": 86.0,
  479        "voltage_v": 49.22,
  480        "current_a": -6.18,
  481        "temperature_c": 31.0,
  482        "charging": false
  483      }
  484    },
  485    "temperatures": {
  486      "key": "temperatures",
  487      "label": "Temperatures",
  488      "supported": true,
  489      "available": true,
  490      "state": "LIVE",
  491      "freshness": {
  492        "received": true,
  493        "last_update": 1791062044959.7095,
  494        "age_ms": 0,
  495        "stale": false,
  496        "stale_after_ms": 1000
  497      },
  498      "timestamp": 1791062044959.7095,
  499      "source": "/low_state",
  500      "origin": "MOCK",
  501      "reason": "",
  502      "devices": [],
  503      "extensions": {},
  504      "values": {
  505        "readings": [
  506          {
  507            "name": "head_yaw",
  508            "celsius": 38.0,
  509            "kind": "motor",
  510            "group": "Head"
  511          },
  512          {
  513            "name": "head_pitch",
  514            "celsius": 39.0,
  515            "kind": "motor",
  516            "group": "Head"
  517          },
  518          {
  519            "name": "left_shoulder_pitch",
  520            "celsius": 40.0,
  521            "kind": "motor",
  522            "group": "Left Arm"
  523          },
  524          {
  525            "name": "left_shoulder_roll",
  526            "celsius": 41.0,
  527            "kind": "motor",
  528            "group": "Left Arm"
  529          },
  530          {
  531            "name": "left_elbow_pitch",
  532            "celsius": 42.0,
  533            "kind": "motor",
  534            "group": "Left Arm"
  535          },
  536          {
  537            "name": "left_elbow_yaw",
  538            "celsius": 43.0,
  539            "kind": "motor",
  540            "group": "Left Arm"
  541          },
  542          {
  543            "name": "left_wrist_pitch",
  544            "celsius": 44.0,
  545            "kind": "motor",
  546            "group": "Left Arm"
  547          },
  548          {
  549            "name": "left_wrist_yaw",
  550            "celsius": 38.0,
  551            "kind": "motor",
  552            "group": "Left Arm"
  553          },
  554          {
  555            "name": "left_hand_roll",
  556            "celsius": 39.0,
  557            "kind": "motor",
  558            "group": "Left Arm"
  559          },
  560          {
  561            "name": "right_shoulder_pitch",
  562            "celsius": 40.0,
  563            "kind": "motor",
  564            "group": "Right Arm"
  565          },
  566          {
  567            "name": "right_shoulder_roll",
  568            "celsius": 41.0,
  569            "kind": "motor",
  570            "group": "Right Arm"
  571          },
  572          {
  573            "name": "right_elbow_pitch",
  574            "celsius": 42.0,
  575            "kind": "motor",
  576            "group": "Right Arm"
  577          },
  578          {
  579            "name": "right_elbow_yaw",
  580            "celsius": 43.0,
  581            "kind": "motor",
  582            "group": "Right Arm"
  583          },
  584          {
  585            "name": "right_wrist_pitch",
  586            "celsius": 44.0,
  587            "kind": "motor",
  588            "group": "Right Arm"
  589          },
  590          {
  591            "name": "right_wrist_yaw",
  592            "celsius": 38.0,
  593            "kind": "motor",
  594            "group": "Right Arm"
  595          },
  596          {
  597            "name": "right_hand_roll",
  598            "celsius": 39.0,
  599            "kind": "motor",
  600            "group": "Right Arm"
  601          },
  602          {
  603            "name": "waist",
  604            "celsius": 40.0,
  605            "kind": "motor",
  606            "group": "Waist"
  607          },
  608          {
  609            "name": "left_hip_pitch",
  610            "celsius": 41.0,
  611            "kind": "motor",
  612            "group": "Left Leg"
  613          },
  614          {
  615            "name": "left_hip_roll",
  616            "celsius": 42.0,
  617            "kind": "motor",
  618            "group": "Left Leg"
  619          },
  620          {
  621            "name": "left_hip_yaw",
  622            "celsius": 43.0,
  623            "kind": "motor",
  624            "group": "Left Leg"
  625          },
  626          {
  627            "name": "left_knee_pitch",
  628            "celsius": 44.0,
  629            "kind": "motor",
  630            "group": "Left Leg"
  631          },
  632          {
  633            "name": "crank_up_left",
  634            "celsius": 38.0,
  635            "kind": "motor",
  636            "group": "Left Leg"
  637          },
  638          {
  639            "name": "crank_down_left",
  640            "celsius": 39.0,
  641            "kind": "motor",
  642            "group": "Left Leg"
  643          },
  644          {
  645            "name": "right_hip_pitch",
  646            "celsius": 40.0,
  647            "kind": "motor",
  648            "group": "Right Leg"
  649          },
  650          {
  651            "name": "right_hip_roll",
  652            "celsius": 41.0,
  653            "kind": "motor",
  654            "group": "Right Leg"
  655          },
  656          {
  657            "name": "right_hip_yaw",
  658            "celsius": 42.0,
  659            "kind": "motor",
  660            "group": "Right Leg"
  661          },
  662          {
  663            "name": "right_knee_pitch",
  664            "celsius": 43.0,
  665            "kind": "motor",
  666            "group": "Right Leg"
  667          },
  668          {
  669            "name": "crank_up_right",
  670            "celsius": 44.0,
  671            "kind": "motor",
  672            "group": "Right Leg"
  673          },
  674          {
  675            "name": "crank_down_right",
  676            "celsius": 38.0,
  677            "kind": "motor",
  678            "group": "Right Leg"
  679          }
  680        ],
  681        "max_c": 44.0,
  682        "mean_c": 40.9,
  683        "hottest": "left_wrist_pitch"
  684      }
  685    },
  686    "compute": {
  687      "key": "compute",
  688      "label": "Compute",
  689      "supported": true,
  690      "available": true,
  691      "state": "LIVE",
  692      "freshness": {
  693        "received": true,
  694        "last_update": 1791410931454.7942,
  695        "age_ms": 64,
  696        "stale": false,
  697        "stale_after_ms": 10000
  698      },
  699      "timestamp": 1791410931454.7942,
  700      "source": "Dashboard computer (workstation)",
  701      "origin": "DASHBOARD",
  702      "reason": "The robot does not report its own load (the Booster SDK publishes no CPU / GPU load or temperature)",
  703      "devices": [],
  704      "extensions": {},
  705      "values": {
  706        "host": "workstation",
  707        "cpu_percent": 42.0,
  708        "cpu_cores": 16,
  709        "load_1m": 3.2,
  710        "memory_percent": 58.0,
  711        "memory_used_gb": 9.0,
  712        "memory_total_gb": 15.5,
  713        "cpu_temperature_c": null,
  714        "gpu_name": "NVIDIA GeForce RTX 2060",
  715        "gpu_percent": 91.0,
  716        "gpu_memory_percent": 40.0,
  717        "gpu_temperature_c": 61.0,
  718        "perception_cpu_percent": 120.0
  719      }
  720    },
  721    "network": {
  722      "key": "network",
  723      "label": "Network",
  724      "supported": true,
  725      "available": true,
  726      "state": "LIVE",
  727      "freshness": {
  728        "received": true,
  729        "last_update": 1791062044959.7095,
  730        "age_ms": 0,
  731        "stale": false,
  732        "stale_after_ms": 1000
  733      },
  734      "timestamp": 1791062044959.7095,
  735      "source": "robot DDS traffic",
  736      "origin": "MOCK",
  737      "reason": "",
  738      "devices": [],
  739      "extensions": {},
  740      "values": {
  741        "transport": "mock feed",
  742        "link": "MOCK",
  743        "detail": "Simulated"
  744      }
  745    },
  746    "odometry": {
  747      "key": "odometry",
  748      "label": "Odometry",
  749      "supported": true,
  750      "available": true,
  751      "state": "LIVE",
  752      "freshness": {
  753        "received": true,
  754        "last_update": 1791062044959.7407,
  755        "age_ms": 0,
  756        "stale": false,
  757        "stale_after_ms": 1000
  758      },
  759      "timestamp": 1791062044959.7407,
  760      "source": "/odometer_state",
  761      "origin": "MOCK",
  762      "reason": "",
  763      "devices": [],
  764      "extensions": {},
  765      "values": {
  766        "x": 0.0,
  767        "y": 0.0,
  768        "yaw": 0.0,
  769        "frame": "odom",
  770        "units": {
  771          "position": "m",
  772          "yaw": "rad"
  773        }
  774      }
  775    },
  776    "contact": {
  777      "key": "contact",
  778      "label": "Contact",
  779      "supported": false,
  780      "available": false,
  781      "state": "NOT_REPORTED",
  782      "freshness": null,
  783      "timestamp": null,
  784      "source": null,
  785      "origin": "NONE",
  786      "reason": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface",
  787      "devices": [],
  788      "extensions": {},
  789      "values": null
  790    },
  791    "cameras": {
  792      "key": "cameras",
  793      "label": "Cameras",
  794      "supported": true,
  795      "available": false,
  796      "state": "UNAVAILABLE",
  797      "freshness": null,
  798      "timestamp": null,
  799      "source": null,
  800      "origin": "NONE",
  801      "reason": "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)",
  802      "devices": [
  803        "Head stereo camera",
  804        "Waist stereo camera"
  805      ],
  806      "extensions": {},
  807      "values": null
  808    },
  809    "depth": {
  810      "key": "depth",
  811      "label": "Depth",
  812      "supported": true,
  813      "available": false,
  814      "state": "UNAVAILABLE",
  815      "freshness": null,
  816      "timestamp": null,
  817      "source": null,
  818      "origin": "NONE",
  819      "reason": "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)",
  820      "devices": [],
  821      "extensions": {},
  822      "values": null
  823    },
  824    "lidar": {
  825      "key": "lidar",
  826      "label": "LiDAR",
  827      "supported": false,
  828      "available": false,
  829      "state": "NOT_REPORTED",
  830      "freshness": null,
  831      "timestamp": null,
  832      "source": null,
  833      "origin": "NONE",
  834      "reason": "No LiDAR configured (optional equipment)",
  835      "devices": [],
  836      "extensions": {},
  837      "values": null
  838    },
  839    "audio": {
  840      "key": "audio",
  841      "label": "Microphones / audio",
  842      "supported": true,
  843      "available": false,
  844      "state": "UNAVAILABLE",
  845      "freshness": null,
  846      "timestamp": null,
  847      "source": null,
  848      "origin": "NONE",
  849      "reason": "Mock mode: no microphone (start the dashboard with --ros to hear the robot)",
  850      "devices": [
  851        "Microphone"
  852      ],
  853      "extensions": {},
  854      "values": null
  855    },
  856    "robot_specific": [
  857      {
  858        "key": "fall_detection",
  859        "label": "Fall detection",
  860        "state": "LIVE",
  861        "value": "IS_READY",
  862        "detail": "no recovery available",
  863        "freshness": {
  864          "received": true,
  865          "last_update": 1791062044561.5532,
  866          "age_ms": 398,
  867          "stale": false,
  868          "stale_after_ms": 0
  869        },
  870        "source": "/fall_down",
  871        "origin": "MOCK"
  872      }
  873    ],
  874    "sources": [
  875      {
  876        "key": "low_state",
  877        "name": "/low_state",
  878        "state": "LIVE",
  879        "rate_hz": 10.0,
  880        "freshness": {
  881          "received": true,
  882          "last_update": 1791410931452.213,
  883          "age_ms": 1,
  884          "stale": false,
  885          "stale_after_ms": 1000
  886        },
  887        "error": null
  888      },
  889      {
  890        "key": "robot_states",
  891        "name": "/robot_states",
  892        "state": "LIVE",
  893        "rate_hz": 10.0,
  894        "freshness": {
  895          "received": true,
  896          "last_update": 1791410931452.2446,
  897          "age_ms": 1,
  898          "stale": false,
  899          "stale_after_ms": 3000
  900        },
  901        "error": null
  902      },
  903      {
  904        "key": "odometer",
  905        "name": "/odometer_state",
  906        "state": "LIVE",
  907        "rate_hz": 10.0,
  908        "freshness": {
  909          "received": true,
  910          "last_update": 1791410931452.2664,
  911          "age_ms": 1,
  912          "stale": false,
  913          "stale_after_ms": 1000
  914        },
  915        "error": null
  916      },
  917      {
  918        "key": "fall_down",
  919        "name": "/fall_down",
  920        "state": "LIVE",
  921        "rate_hz": 1.0,
  922        "freshness": {
  923          "received": true,
  924          "last_update": 1791410931452.2764,
  925          "age_ms": 1,
  926          "stale": false,
  927          "stale_after_ms": 0
  928        },
  929        "error": null
  930      },
  931      {
  932        "key": "battery",
  933        "name": "/booster_t2/battery_state",
  934        "state": "LIVE",
  935        "rate_hz": 1.0,
  936        "freshness": {
  937          "received": true,
  938          "last_update": 1791410931452.3213,
  939          "age_ms": 1,
  940          "stale": false,
  941          "stale_after_ms": 5000
  942        },
  943        "error": null
  944      }
  945    ],
  946    "extensions": {
  947      "booster_t2": {
  948        "joint_layout": "T2 (SDK JointIndexWith7DofArm)",
  949        "motors": {
  950          "count": 29,
  951          "max_temp_c": 44.0,
  952          "mean_temp_c": 40.9,
  953          "hottest_index": 6,
  954          "lost_total": 0
  955        }
  956      }
  957    }
  958  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791062044961.5413, | Configuration field | Sets server_time to 1791062044961.5413,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "supported", | Configuration field | Sets capability to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "detail": "Mock feed: simulated robot topics", | Configuration field | Sets detail to "Mock feed: simulated robot topics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "joints": { | Configuration field | Sets joints to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "key": "joints", | Configuration field | Sets key to "joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "label": "Joints", | Configuration field | Sets label to "Joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "last_update": 1791062044959.7095, | Configuration field | Sets last_update to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "timestamp": 1791062044959.7095, | Configuration field | Sets timestamp to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | "name": "head_yaw", | Configuration field | Sets name to "head_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "group": "Head", | Configuration field | Sets group to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "position": 0.0066, | Configuration field | Sets position to 0.0066,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "velocity": 0.0198, | Configuration field | Sets velocity to 0.0198,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "effort": 0.0318, | Configuration field | Sets effort to 0.0318,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "temperature_c": 38.0, | Configuration field | Sets temperature_c to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | "name": "head_pitch", | Configuration field | Sets name to "head_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "group": "Head", | Configuration field | Sets group to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "position": 0.0453, | Configuration field | Sets position to 0.0453,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "velocity": 0.0085, | Configuration field | Sets velocity to 0.0085,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "effort": 0.3493, | Configuration field | Sets effort to 0.3493,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "temperature_c": 39.0, | Configuration field | Sets temperature_c to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "position": 0.0423, | Configuration field | Sets position to 0.0423,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "velocity": -0.0107, | Configuration field | Sets velocity to -0.0107,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "effort": -0.3226, | Configuration field | Sets effort to -0.3226,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "position": 0.0004, | Configuration field | Sets position to 0.0004,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "velocity": -0.02, | Configuration field | Sets velocity to -0.02,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "effort": -0.0808, | Configuration field | Sets effort to -0.0808,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "temperature_c": 41.0, | Configuration field | Sets temperature_c to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "position": -0.0418, | Configuration field | Sets position to -0.0418,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "velocity": -0.011, | Configuration field | Sets velocity to -0.011,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "effort": 0.3899, | Configuration field | Sets effort to 0.3899,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "temperature_c": 42.0, | Configuration field | Sets temperature_c to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "position": -0.0456, | Configuration field | Sets position to -0.0456,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "velocity": 0.0082, | Configuration field | Sets velocity to 0.0082,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "effort": -0.2436, | Configuration field | Sets effort to -0.2436,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "temperature_c": 43.0, | Configuration field | Sets temperature_c to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "position": -0.0075, | Configuration field | Sets position to -0.0075,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "velocity": 0.0198, | Configuration field | Sets velocity to 0.0198,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "effort": -0.1871, | Configuration field | Sets effort to -0.1871,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "temperature_c": 44.0, | Configuration field | Sets temperature_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "position": 0.0376, | Configuration field | Sets position to 0.0376,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "velocity": 0.0132, | Configuration field | Sets velocity to 0.0132,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "effort": 0.3993, | Configuration field | Sets effort to 0.3993,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "temperature_c": 38.0, | Configuration field | Sets temperature_c to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "position": 0.0481, | Configuration field | Sets position to 0.0481,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "velocity": -0.0055, | Configuration field | Sets velocity to -0.0055,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "effort": -0.1453, | Configuration field | Sets effort to -0.1453,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "temperature_c": 39.0, | Configuration field | Sets temperature_c to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "position": 0.0144, | Configuration field | Sets position to 0.0144,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "velocity": -0.0192, | Configuration field | Sets velocity to -0.0192,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "effort": -0.2784, | Configuration field | Sets effort to -0.2784,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "position": -0.0325, | Configuration field | Sets position to -0.0325,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "velocity": -0.0152, | Configuration field | Sets velocity to -0.0152,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "effort": 0.377, | Configuration field | Sets effort to 0.377,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "temperature_c": 41.0, | Configuration field | Sets temperature_c to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "position": -0.0495, | Configuration field | Sets position to -0.0495,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "velocity": 0.0027, | Configuration field | Sets velocity to 0.0027,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "effort": -0.0354, | Configuration field | Sets effort to -0.0354,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "temperature_c": 42.0, | Configuration field | Sets temperature_c to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "position": -0.021, | Configuration field | Sets position to -0.021,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "velocity": 0.0181, | Configuration field | Sets velocity to 0.0181,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "effort": -0.3476, | Configuration field | Sets effort to -0.3476,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "temperature_c": 43.0, | Configuration field | Sets temperature_c to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "position": 0.0268, | Configuration field | Sets position to 0.0268,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "velocity": 0.0169, | Configuration field | Sets velocity to 0.0169,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "effort": 0.3247, | Configuration field | Sets effort to 0.3247,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "temperature_c": 44.0, | Configuration field | Sets temperature_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "position": 0.05, | Configuration field | Sets position to 0.05,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "velocity": 0.0001, | Configuration field | Sets velocity to 0.0001,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "effort": 0.0774, | Configuration field | Sets effort to 0.0774,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "temperature_c": 38.0, | Configuration field | Sets temperature_c to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "position": 0.0272, | Configuration field | Sets position to 0.0272,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "velocity": -0.0168, | Configuration field | Sets velocity to -0.0168,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "effort": -0.389, | Configuration field | Sets effort to -0.389,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "temperature_c": 39.0, | Configuration field | Sets temperature_c to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | "name": "waist", | Configuration field | Sets name to "waist",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "index": 16, | Configuration field | Sets index to 16,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "group": "Waist", | Configuration field | Sets group to "Waist",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "position": -0.0206, | Configuration field | Sets position to -0.0206,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "velocity": -0.0182, | Configuration field | Sets velocity to -0.0182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "effort": 0.2464, | Configuration field | Sets effort to 0.2464,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | "name": "left_hip_pitch", | Configuration field | Sets name to "left_hip_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "index": 17, | Configuration field | Sets index to 17,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "position": -0.0495, | Configuration field | Sets position to -0.0495,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "velocity": -0.0029, | Configuration field | Sets velocity to -0.0029,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "effort": 0.1839, | Configuration field | Sets effort to 0.1839,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "temperature_c": 41.0, | Configuration field | Sets temperature_c to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | "name": "left_hip_roll", | Configuration field | Sets name to "left_hip_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "index": 18, | Configuration field | Sets index to 18,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "position": -0.0328, | Configuration field | Sets position to -0.0328,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "velocity": 0.0151, | Configuration field | Sets velocity to 0.0151,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "effort": -0.3995, | Configuration field | Sets effort to -0.3995,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "temperature_c": 42.0, | Configuration field | Sets temperature_c to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | "name": "left_hip_yaw", | Configuration field | Sets name to "left_hip_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "index": 19, | Configuration field | Sets index to 19,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "position": 0.014, | Configuration field | Sets position to 0.014,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "velocity": 0.0192, | Configuration field | Sets velocity to 0.0192,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "effort": 0.1486, | Configuration field | Sets effort to 0.1486,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "temperature_c": 43.0, | Configuration field | Sets temperature_c to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 | "name": "left_knee_pitch", | Configuration field | Sets name to "left_knee_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "index": 20, | Configuration field | Sets index to 20,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "position": 0.0479, | Configuration field | Sets position to 0.0479,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "velocity": 0.0057, | Configuration field | Sets velocity to 0.0057,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "effort": 0.2759, | Configuration field | Sets effort to 0.2759,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "temperature_c": 44.0, | Configuration field | Sets temperature_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | "name": "crank_up_left", | Configuration field | Sets name to "crank_up_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "index": 21, | Configuration field | Sets index to 21,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "position": 0.0378, | Configuration field | Sets position to 0.0378,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "velocity": -0.0131, | Configuration field | Sets velocity to -0.0131,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | "effort": -0.3782, | Configuration field | Sets effort to -0.3782,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "temperature_c": 38.0, | Configuration field | Sets temperature_c to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | "name": "crank_down_left", | Configuration field | Sets name to "crank_down_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "index": 22, | Configuration field | Sets index to 22,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "group": "Left Leg", | Configuration field | Sets group to "Left Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "position": -0.0071, | Configuration field | Sets position to -0.0071,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "velocity": -0.0198, | Configuration field | Sets velocity to -0.0198,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "effort": 0.0389, | Configuration field | Sets effort to 0.0389,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "temperature_c": 39.0, | Configuration field | Sets temperature_c to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 | "name": "right_hip_pitch", | Configuration field | Sets name to "right_hip_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "index": 23, | Configuration field | Sets index to 23,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "position": -0.0455, | Configuration field | Sets position to -0.0455,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "velocity": -0.0083, | Configuration field | Sets velocity to -0.0083,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "effort": 0.3458, | Configuration field | Sets effort to 0.3458,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | "name": "right_hip_roll", | Configuration field | Sets name to "right_hip_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "index": 24, | Configuration field | Sets index to 24,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "position": -0.0421, | Configuration field | Sets position to -0.0421,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "velocity": 0.0108, | Configuration field | Sets velocity to 0.0108,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "effort": -0.3267, | Configuration field | Sets effort to -0.3267,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "temperature_c": 41.0, | Configuration field | Sets temperature_c to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "name": "right_hip_yaw", | Configuration field | Sets name to "right_hip_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "index": 25, | Configuration field | Sets index to 25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "velocity": 0.02, | Configuration field | Sets velocity to 0.02,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "effort": -0.0739, | Configuration field | Sets effort to -0.0739,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "temperature_c": 42.0, | Configuration field | Sets temperature_c to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | "name": "right_knee_pitch", | Configuration field | Sets name to "right_knee_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "index": 26, | Configuration field | Sets index to 26,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "position": 0.0421, | Configuration field | Sets position to 0.0421,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "velocity": 0.0108, | Configuration field | Sets velocity to 0.0108,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "effort": 0.3882, | Configuration field | Sets effort to 0.3882,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "temperature_c": 43.0, | Configuration field | Sets temperature_c to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 380 | "name": "crank_up_right", | Configuration field | Sets name to "crank_up_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "index": 27, | Configuration field | Sets index to 27,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "position": 0.0455, | Configuration field | Sets position to 0.0455,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "velocity": -0.0083, | Configuration field | Sets velocity to -0.0083,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "effort": -0.2492, | Configuration field | Sets effort to -0.2492,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "temperature_c": 44.0, | Configuration field | Sets temperature_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | "name": "crank_down_right", | Configuration field | Sets name to "crank_down_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "index": 28, | Configuration field | Sets index to 28,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "group": "Right Leg", | Configuration field | Sets group to "Right Leg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "position": 0.0071, | Configuration field | Sets position to 0.0071,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "velocity": -0.0198, | Configuration field | Sets velocity to -0.0198,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "effort": -0.1808, | Configuration field | Sets effort to -0.1808,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "temperature_c": 38.0, | Configuration field | Sets temperature_c to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "lost": 0 | Configuration field | Sets lost to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | "layout": "T2 (SDK JointIndexWith7DofArm)", | Configuration field | Sets layout to "T2 (SDK JointIndexWith7DofArm)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "expected_count": 29, | Configuration field | Sets expected_count to 29,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "units": { | Configuration field | Sets units to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "position": "rad", | Configuration field | Sets position to "rad",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "velocity": "rad/s", | Configuration field | Sets velocity to "rad/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "effort": "N\\u00b7m", | Configuration field | Sets effort to "N\\u00b7m",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "temperature": "\\u00b0C" | Configuration field | Sets temperature to "\\u00b0C". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "last_update": 1791062044959.7095, | Configuration field | Sets last_update to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 | "timestamp": 1791062044959.7095, | Configuration field | Sets timestamp to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "orientation": { | Configuration field | Sets orientation to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "roll": 0.001980363071320386, | Configuration field | Sets roll to 0.001980363071320386,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "pitch": 0.002105632127175453, | Configuration field | Sets pitch to 0.002105632127175453,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "yaw": 0.0, | Configuration field | Sets yaw to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "unit": "rad" | Configuration field | Sets unit to "rad". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | "quaternion": null, | Configuration field | Sets quaternion to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | "angular_velocity": { | Configuration field | Sets angular_velocity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | "x": 0.0014848342621669593, | Configuration field | Sets x to 0.0014848342621669593,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "y": 0.0011688965128781469, | Configuration field | Sets y to 0.0011688965128781469,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "z": 0.0, | Configuration field | Sets z to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "unit": "rad/s" | Configuration field | Sets unit to "rad/s". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 | "linear_acceleration": { | Configuration field | Sets linear_acceleration to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "x": 0.007759156584692233, | Configuration field | Sets x to 0.007759156584692233,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "y": 0.009216771249931116, | Configuration field | Sets y to 0.009216771249931116,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "z": 9.81, | Configuration field | Sets z to 9.81,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "unit": "m/s\\u00b2" | Configuration field | Sets unit to "m/s\\u00b2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 455 | "frame": "body" | Configuration field | Sets frame to "body". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 | "battery": { | Configuration field | Sets battery to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "key": "battery", | Configuration field | Sets key to "battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "label": "Battery", | Configuration field | Sets label to "Battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | "last_update": 1791410931452.3213, | Configuration field | Sets last_update to 1791410931452.3213,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "stale_after_ms": 5000 | Configuration field | Sets stale_after_ms to 5000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 471 | "timestamp": 1791410931452.3213, | Configuration field | Sets timestamp to 1791410931452.3213,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "source": "/booster_t2/battery_state", | Configuration field | Sets source to "/booster_t2/battery_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | "percent": 86.0, | Configuration field | Sets percent to 86.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 479 | "voltage_v": 49.22, | Configuration field | Sets voltage_v to 49.22,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | "current_a": -6.18, | Configuration field | Sets current_a to -6.18,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "temperature_c": 31.0, | Configuration field | Sets temperature_c to 31.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "charging": false | Configuration field | Sets charging to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 485 | "temperatures": { | Configuration field | Sets temperatures to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "key": "temperatures", | Configuration field | Sets key to "temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "label": "Temperatures", | Configuration field | Sets label to "Temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "last_update": 1791062044959.7095, | Configuration field | Sets last_update to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 498 | "timestamp": 1791062044959.7095, | Configuration field | Sets timestamp to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "readings": [ | Configuration field | Sets readings to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | "name": "head_yaw", | Configuration field | Sets name to "head_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "celsius": 38.0, | Configuration field | Sets celsius to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "group": "Head" | Configuration field | Sets group to "Head". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 512 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 513 | "name": "head_pitch", | Configuration field | Sets name to "head_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | "celsius": 39.0, | Configuration field | Sets celsius to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | "group": "Head" | Configuration field | Sets group to "Head". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 518 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 519 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "celsius": 40.0, | Configuration field | Sets celsius to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 524 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 525 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "celsius": 41.0, | Configuration field | Sets celsius to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 530 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 531 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "celsius": 42.0, | Configuration field | Sets celsius to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 536 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 537 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | "celsius": 43.0, | Configuration field | Sets celsius to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 542 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 543 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | "celsius": 44.0, | Configuration field | Sets celsius to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 548 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 549 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "celsius": 38.0, | Configuration field | Sets celsius to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 555 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "celsius": 39.0, | Configuration field | Sets celsius to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "group": "Left Arm" | Configuration field | Sets group to "Left Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 560 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 561 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | "celsius": 40.0, | Configuration field | Sets celsius to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 567 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "celsius": 41.0, | Configuration field | Sets celsius to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 572 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 573 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "celsius": 42.0, | Configuration field | Sets celsius to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 578 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 579 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | "celsius": 43.0, | Configuration field | Sets celsius to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 584 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 585 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | "celsius": 44.0, | Configuration field | Sets celsius to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 590 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 591 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "celsius": 38.0, | Configuration field | Sets celsius to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 597 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "celsius": 39.0, | Configuration field | Sets celsius to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | "group": "Right Arm" | Configuration field | Sets group to "Right Arm". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 602 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 603 | "name": "waist", | Configuration field | Sets name to "waist",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "celsius": 40.0, | Configuration field | Sets celsius to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "group": "Waist" | Configuration field | Sets group to "Waist". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 608 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 609 | "name": "left_hip_pitch", | Configuration field | Sets name to "left_hip_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | "celsius": 41.0, | Configuration field | Sets celsius to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 615 | "name": "left_hip_roll", | Configuration field | Sets name to "left_hip_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "celsius": 42.0, | Configuration field | Sets celsius to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 620 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 621 | "name": "left_hip_yaw", | Configuration field | Sets name to "left_hip_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "celsius": 43.0, | Configuration field | Sets celsius to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 626 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 | "name": "left_knee_pitch", | Configuration field | Sets name to "left_knee_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | "celsius": 44.0, | Configuration field | Sets celsius to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 632 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 633 | "name": "crank_up_left", | Configuration field | Sets name to "crank_up_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | "celsius": 38.0, | Configuration field | Sets celsius to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 638 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 639 | "name": "crank_down_left", | Configuration field | Sets name to "crank_down_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "celsius": 39.0, | Configuration field | Sets celsius to 39.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "group": "Left Leg" | Configuration field | Sets group to "Left Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 644 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 645 | "name": "right_hip_pitch", | Configuration field | Sets name to "right_hip_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "celsius": 40.0, | Configuration field | Sets celsius to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 651 | "name": "right_hip_roll", | Configuration field | Sets name to "right_hip_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "celsius": 41.0, | Configuration field | Sets celsius to 41.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 656 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 657 | "name": "right_hip_yaw", | Configuration field | Sets name to "right_hip_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | "celsius": 42.0, | Configuration field | Sets celsius to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 662 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 663 | "name": "right_knee_pitch", | Configuration field | Sets name to "right_knee_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "celsius": 43.0, | Configuration field | Sets celsius to 43.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 669 | "name": "crank_up_right", | Configuration field | Sets name to "crank_up_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | "celsius": 44.0, | Configuration field | Sets celsius to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 674 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | "name": "crank_down_right", | Configuration field | Sets name to "crank_down_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | "celsius": 38.0, | Configuration field | Sets celsius to 38.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "group": "Right Leg" | Configuration field | Sets group to "Right Leg". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 680 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 | "max_c": 44.0, | Configuration field | Sets max_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "mean_c": 40.9, | Configuration field | Sets mean_c to 40.9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "hottest": "left_wrist_pitch" | Configuration field | Sets hottest to "left_wrist_pitch". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | "compute": { | Configuration field | Sets compute to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "key": "compute", | Configuration field | Sets key to "compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "label": "Compute", | Configuration field | Sets label to "Compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 690 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | "last_update": 1791410931454.7942, | Configuration field | Sets last_update to 1791410931454.7942,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | "age_ms": 64, | Configuration field | Sets age_ms to 64,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | "stale_after_ms": 10000 | Configuration field | Sets stale_after_ms to 10000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 699 | "timestamp": 1791410931454.7942, | Configuration field | Sets timestamp to 1791410931454.7942,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | "source": "Dashboard computer (workstation)", | Configuration field | Sets source to "Dashboard computer (workstation)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "origin": "DASHBOARD", | Configuration field | Sets origin to "DASHBOARD",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "reason": "The robot does not report its own load (the Booster SDK publishes no CPU / GPU load or temperature)", | Configuration field | Sets reason to "The robot does not report its own load (the Booster SDK publishes no CPU / GPU load or temperature)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 704 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 705 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | "host": "workstation", | Configuration field | Sets host to "workstation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | "cpu_percent": 42.0, | Configuration field | Sets cpu_percent to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | "cpu_cores": 16, | Configuration field | Sets cpu_cores to 16,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | "load_1m": 3.2, | Configuration field | Sets load_1m to 3.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | "memory_percent": 58.0, | Configuration field | Sets memory_percent to 58.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | "memory_used_gb": 9.0, | Configuration field | Sets memory_used_gb to 9.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | "memory_total_gb": 15.5, | Configuration field | Sets memory_total_gb to 15.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | "cpu_temperature_c": null, | Configuration field | Sets cpu_temperature_c to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | "gpu_name": "NVIDIA GeForce RTX 2060", | Configuration field | Sets gpu_name to "NVIDIA GeForce RTX 2060",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | "gpu_percent": 91.0, | Configuration field | Sets gpu_percent to 91.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | "gpu_memory_percent": 40.0, | Configuration field | Sets gpu_memory_percent to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | "gpu_temperature_c": 61.0, | Configuration field | Sets gpu_temperature_c to 61.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 718 | "perception_cpu_percent": 120.0 | Configuration field | Sets perception_cpu_percent to 120.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 720 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 721 | "network": { | Configuration field | Sets network to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 723 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 726 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | "last_update": 1791062044959.7095, | Configuration field | Sets last_update to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 732 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 734 | "timestamp": 1791062044959.7095, | Configuration field | Sets timestamp to 1791062044959.7095,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | "source": "robot DDS traffic", | Configuration field | Sets source to "robot DDS traffic",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 739 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 740 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | "transport": "mock feed", | Configuration field | Sets transport to "mock feed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | "link": "MOCK", | Configuration field | Sets link to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | "detail": "Simulated" | Configuration field | Sets detail to "Simulated". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 745 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 746 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 747 | "key": "odometry", | Configuration field | Sets key to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 748 | "label": "Odometry", | Configuration field | Sets label to "Odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 752 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | "last_update": 1791062044959.7407, | Configuration field | Sets last_update to 1791062044959.7407,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 759 | "timestamp": 1791062044959.7407, | Configuration field | Sets timestamp to 1791062044959.7407,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | "source": "/odometer_state", | Configuration field | Sets source to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 761 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 763 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 764 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | "x": 0.0, | Configuration field | Sets x to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | "y": 0.0, | Configuration field | Sets y to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | "yaw": 0.0, | Configuration field | Sets yaw to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 769 | "frame": "odom", | Configuration field | Sets frame to "odom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | "units": { | Configuration field | Sets units to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | "position": "m", | Configuration field | Sets position to "m",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | "yaw": "rad" | Configuration field | Sets yaw to "rad". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 774 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 775 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 776 | "contact": { | Configuration field | Sets contact to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | "key": "contact", | Configuration field | Sets key to "contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | "label": "Contact", | Configuration field | Sets label to "Contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 781 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | "reason": "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface", | Configuration field | Sets reason to "No foot-contact or force / torque topic in the Booster SDK or ROS 2 interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 787 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 791 | "cameras": { | Configuration field | Sets cameras to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | "key": "cameras", | Configuration field | Sets key to "cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | "label": "Cameras", | Configuration field | Sets label to "Cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 796 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 797 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | "reason": "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)", | Configuration field | Sets reason to "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | "devices": [ | Configuration field | Sets devices to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | "Head stereo camera", | Statement / continuation | Contributes "Head stereo camera", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 804 | "Waist stereo camera" | Statement / continuation | Contributes "Waist stereo camera" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 805 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 806 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 809 | "depth": { | Configuration field | Sets depth to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 810 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | "label": "Depth", | Configuration field | Sets label to "Depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 812 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | "reason": "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)", | Configuration field | Sets reason to "Mock mode: no camera images (start the dashboard with --ros to show the robot's cameras)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 820 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 822 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 824 | "lidar": { | Configuration field | Sets lidar to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | "key": "lidar", | Configuration field | Sets key to "lidar",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | "label": "LiDAR", | Configuration field | Sets label to "LiDAR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | "reason": "No LiDAR configured (optional equipment)", | Configuration field | Sets reason to "No LiDAR configured (optional equipment)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 836 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 839 | "audio": { | Configuration field | Sets audio to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | "label": "Microphones / audio", | Configuration field | Sets label to "Microphones / audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | "reason": "Mock mode: no microphone (start the dashboard with --ros to hear the robot)", | Configuration field | Sets reason to "Mock mode: no microphone (start the dashboard with --ros to hear the robot)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | "devices": [ | Configuration field | Sets devices to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | "Microphone" | Statement / continuation | Contributes "Microphone" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 852 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 853 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 856 | "robot_specific": [ | Configuration field | Sets robot_specific to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 857 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 858 | "key": "fall_detection", | Configuration field | Sets key to "fall_detection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | "label": "Fall detection", | Configuration field | Sets label to "Fall detection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 861 | "value": "IS_READY", | Configuration field | Sets value to "IS_READY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | "detail": "no recovery available", | Configuration field | Sets detail to "no recovery available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | "last_update": 1791062044561.5532, | Configuration field | Sets last_update to 1791062044561.5532,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | "age_ms": 398, | Configuration field | Sets age_ms to 398,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 869 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 870 | "source": "/fall_down", | Configuration field | Sets source to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | "origin": "MOCK" | Configuration field | Sets origin to "MOCK". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 873 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 874 | "sources": [ | Configuration field | Sets sources to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 876 | "key": "low_state", | Configuration field | Sets key to "low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | "name": "/low_state", | Configuration field | Sets name to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 882 | "last_update": 1791410931452.213, | Configuration field | Sets last_update to 1791410931452.213,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 884 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 885 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 887 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 889 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 890 | "key": "robot_states", | Configuration field | Sets key to "robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | "name": "/robot_states", | Configuration field | Sets name to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 896 | "last_update": 1791410931452.2446, | Configuration field | Sets last_update to 1791410931452.2446,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 901 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 903 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 904 | "key": "odometer", | Configuration field | Sets key to "odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | "name": "/odometer_state", | Configuration field | Sets name to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | "last_update": 1791410931452.2664, | Configuration field | Sets last_update to 1791410931452.2664,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 911 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 913 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 915 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 916 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 917 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 918 | "key": "fall_down", | Configuration field | Sets key to "fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | "name": "/fall_down", | Configuration field | Sets name to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | "rate_hz": 1.0, | Configuration field | Sets rate_hz to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 924 | "last_update": 1791410931452.2764, | Configuration field | Sets last_update to 1791410931452.2764,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 926 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 928 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 929 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 931 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 932 | "key": "battery", | Configuration field | Sets key to "battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | "name": "/booster_t2/battery_state", | Configuration field | Sets name to "/booster_t2/battery_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 935 | "rate_hz": 1.0, | Configuration field | Sets rate_hz to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 937 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | "last_update": 1791410931452.3213, | Configuration field | Sets last_update to 1791410931452.3213,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 939 | "age_ms": 1, | Configuration field | Sets age_ms to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 940 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | "stale_after_ms": 5000 | Configuration field | Sets stale_after_ms to 5000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 943 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 945 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 946 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | "booster_t2": { | Configuration field | Sets booster_t2 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 948 | "joint_layout": "T2 (SDK JointIndexWith7DofArm)", | Configuration field | Sets joint_layout to "T2 (SDK JointIndexWith7DofArm)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | "motors": { | Configuration field | Sets motors to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 950 | "count": 29, | Configuration field | Sets count to 29,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | "max_temp_c": 44.0, | Configuration field | Sets max_temp_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 952 | "mean_temp_c": 40.9, | Configuration field | Sets mean_temp_c to 40.9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | "hottest_index": 6, | Configuration field | Sets hottest_index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | "lost_total": 0 | Configuration field | Sets lost_total to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 956 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 957 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 958 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-458ffc172b3060"></a>

#### 10.676 Booster_T2/dashboard/frontend/src/test/fixtures/sensors_booster_ros_no_data.json

- Package and format — · json · test/development. 302 lines.
- Role sensors booster ros no data — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791062045129.5664,
    4    "capability": "supported",
    5    "origin": "ROBOT",
    6    "detail": "Booster T2 ROS 2 topics (no_data)",
    7    "joints": {
    8      "key": "joints",
    9      "label": "Joints",
   10      "supported": true,
   11      "available": false,
   12      "state": "NO_DATA",
   13      "freshness": {
   14        "received": false,
   15        "last_update": null,
   16        "age_ms": null,
   17        "stale": true,
   18        "stale_after_ms": 1000
   19      },
   20      "timestamp": null,
   21      "source": "/low_state",
   22      "origin": "ROBOT",
   23      "reason": "No data on /low_state",
   24      "devices": [],
   25      "extensions": {},
   26      "values": null
   27    },
   28    "imu": {
   29      "key": "imu",
   30      "label": "IMU",
   31      "supported": true,
   32      "available": false,
   33      "state": "NO_DATA",
   34      "freshness": {
   35        "received": false,
   36        "last_update": null,
   37        "age_ms": null,
   38        "stale": true,
   39        "stale_after_ms": 1000
   40      },
   41      "timestamp": null,
   42      "source": "/low_state",
   43      "origin": "ROBOT",
   44      "reason": "No data on /low_state",
   45      "devices": [],
   46      "extensions": {},
   47      "values": null
   48    },
   49    "battery": {
   50      "key": "battery",
   51      "label": "Battery",
   52      "supported": false,
   53      "available": false,
   54      "state": "NOT_REPORTED",
   55      "freshness": null,
   56      "timestamp": null,
   57      "source": null,
   58      "origin": "NONE",
   59      "reason": "No battery topic in booster_interface (ROS 2); the SDK's DDS BatteryState is not bridged to the dashboard",
   60      "devices": [],
   61      "extensions": {},
   62      "values": null
   63    },
   64    "temperatures": {
   65      "key": "temperatures",
   66      "label": "Temperatures",
   67      "supported": true,
   68      "available": false,
   69      "state": "NO_DATA",
   70      "freshness": {
   71        "received": false,
   72        "last_update": null,
   73        "age_ms": null,
   74        "stale": true,
   75        "stale_after_ms": 1000
   76      },
   77      "timestamp": null,
   78      "source": "/low_state",
   79      "origin": "ROBOT",
   80      "reason": "No data on /low_state",
   81      "devices": [],
   82      "extensions": {},
   83      "values": null
   84    },
   85    "compute": {
   86      "key": "compute",
   87      "label": "Compute",
   88      "supported": false,
   89      "available": false,
   90      "state": "NOT_REPORTED",
   91      "freshness": null,
   92      "timestamp": null,
   93      "source": null,
   94      "origin": "NONE",
   95      "reason": "CPU / GPU load and temperatures are not published to the dashboard",
   96      "devices": [],
   97      "extensions": {},
   98      "values": null
   99    },
  100    "network": {
  101      "key": "network",
  102      "label": "Network",
  103      "supported": true,
  104      "available": false,
  105      "state": "NO_DATA",
  106      "freshness": {
  107        "received": false,
  108        "last_update": null,
  109        "age_ms": null,
  110        "stale": true,
  111        "stale_after_ms": 1000
  112      },
  113      "timestamp": null,
  114      "source": "robot DDS traffic",
  115      "origin": "ROBOT",
  116      "reason": "No robot DDS traffic on this network",
  117      "devices": [],
  118      "extensions": {},
  119      "values": null
  120    },
  121    "odometry": {
  122      "key": "odometry",
  123      "label": "Odometry",
  124      "supported": true,
  125      "available": false,
  126      "state": "NO_DATA",
  127      "freshness": {
  128        "received": false,
  129        "last_update": null,
  130        "age_ms": null,
  131        "stale": true,
  132        "stale_after_ms": 1000
  133      },
  134      "timestamp": null,
  135      "source": "/odometer_state",
  136      "origin": "ROBOT",
  137      "reason": "No data on /odometer_state",
  138      "devices": [],
  139      "extensions": {},
  140      "values": null
  141    },
  142    "contact": {
  143      "key": "contact",
  144      "label": "Contact",
  145      "supported": false,
  146      "available": false,
  147      "state": "NOT_REPORTED",
  148      "freshness": null,
  149      "timestamp": null,
  150      "source": null,
  151      "origin": "NONE",
  152      "reason": "No foot-contact or force / torque topic in the Booster ROS 2 interface",
  153      "devices": [],
  154      "extensions": {},
  155      "values": null
  156    },
  157    "cameras": {
  158      "key": "cameras",
  159      "label": "Cameras",
  160      "supported": false,
  161      "available": false,
  162      "state": "NOT_REPORTED",
  163      "freshness": null,
  164      "timestamp": null,
  165      "source": null,
  166      "origin": "NONE",
  167      "reason": "Camera streams are not integrated yet (Perception)",
  168      "devices": [
  169        "Head stereo camera",
  170        "Waist stereo camera"
  171      ],
  172      "extensions": {},
  173      "values": null
  174    },
  175    "depth": {
  176      "key": "depth",
  177      "label": "Depth",
  178      "supported": false,
  179      "available": false,
  180      "state": "NOT_REPORTED",
  181      "freshness": null,
  182      "timestamp": null,
  183      "source": null,
  184      "origin": "NONE",
  185      "reason": "No depth stream is integrated",
  186      "devices": [],
  187      "extensions": {},
  188      "values": null
  189    },
  190    "lidar": {
  191      "key": "lidar",
  192      "label": "LiDAR",
  193      "supported": false,
  194      "available": false,
  195      "state": "NOT_REPORTED",
  196      "freshness": null,
  197      "timestamp": null,
  198      "source": null,
  199      "origin": "NONE",
  200      "reason": "No LiDAR configured (optional equipment)",
  201      "devices": [],
  202      "extensions": {},
  203      "values": null
  204    },
  205    "audio": {
  206      "key": "audio",
  207      "label": "Microphones / audio",
  208      "supported": false,
  209      "available": false,
  210      "state": "NOT_REPORTED",
  211      "freshness": null,
  212      "timestamp": null,
  213      "source": null,
  214      "origin": "NONE",
  215      "reason": "The microphone is not a sensor reading: listen to it in the Microphone panel (robot audio service, on demand)",
  216      "devices": [],
  217      "extensions": {},
  218      "values": null
  219    },
  220    "robot_specific": [
  221      {
  222        "key": "fall_detection",
  223        "label": "Fall detection",
  224        "state": "NO_DATA",
  225        "value": null,
  226        "detail": "No data on /fall_down",
  227        "freshness": {
  228          "received": false,
  229          "last_update": null,
  230          "age_ms": null,
  231          "stale": true,
  232          "stale_after_ms": 0
  233        },
  234        "source": "/fall_down",
  235        "origin": "ROBOT"
  236      }
  237    ],
  238    "sources": [
  239      {
  240        "key": "low_state",
  241        "name": "/low_state",
  242        "state": "NO_DATA",
  243        "rate_hz": null,
  244        "freshness": {
  245          "received": false,
  246          "last_update": null,
  247          "age_ms": null,
  248          "stale": true,
  249          "stale_after_ms": 1000
  250        },
  251        "error": null
  252      },
  253      {
  254        "key": "robot_states",
  255        "name": "/robot_states",
  256        "state": "NO_DATA",
  257        "rate_hz": null,
  258        "freshness": {
  259          "received": false,
  260          "last_update": null,
  261          "age_ms": null,
  262          "stale": true,
  263          "stale_after_ms": 3000
  264        },
  265        "error": null
  266      },
  267      {
  268        "key": "odometer",
  269        "name": "/odometer_state",
  270        "state": "NO_DATA",
  271        "rate_hz": null,
  272        "freshness": {
  273          "received": false,
  274          "last_update": null,
  275          "age_ms": null,
  276          "stale": true,
  277          "stale_after_ms": 1000
  278        },
  279        "error": null
  280      },
  281      {
  282        "key": "fall_down",
  283        "name": "/fall_down",
  284        "state": "NO_DATA",
  285        "rate_hz": null,
  286        "freshness": {
  287          "received": false,
  288          "last_update": null,
  289          "age_ms": null,
  290          "stale": true,
  291          "stale_after_ms": 0
  292        },
  293        "error": null
  294      }
  295    ],
  296    "extensions": {
  297      "booster_t2": {
  298        "joint_layout": null,
  299        "motors": null
  300      }
  301    }
  302  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791062045129.5664, | Configuration field | Sets server_time to 1791062045129.5664,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "supported", | Configuration field | Sets capability to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "detail": "Booster T2 ROS 2 topics (no_data)", | Configuration field | Sets detail to "Booster T2 ROS 2 topics (no_data)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "joints": { | Configuration field | Sets joints to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "key": "joints", | Configuration field | Sets key to "joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "label": "Joints", | Configuration field | Sets label to "Joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "reason": "No data on /low_state", | Configuration field | Sets reason to "No data on /low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "reason": "No data on /low_state", | Configuration field | Sets reason to "No data on /low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | "battery": { | Configuration field | Sets battery to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "key": "battery", | Configuration field | Sets key to "battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "label": "Battery", | Configuration field | Sets label to "Battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reason": "No battery topic in booster_interface (ROS 2); the SDK's DDS BatteryState is not bridged to the dashboard", | Configuration field | Sets reason to "No battery topic in booster_interface (ROS 2); the SDK's DDS BatteryState is not bridged to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | "temperatures": { | Configuration field | Sets temperatures to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "key": "temperatures", | Configuration field | Sets key to "temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "label": "Temperatures", | Configuration field | Sets label to "Temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "reason": "No data on /low_state", | Configuration field | Sets reason to "No data on /low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "compute": { | Configuration field | Sets compute to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "key": "compute", | Configuration field | Sets key to "compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "label": "Compute", | Configuration field | Sets label to "Compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "reason": "CPU / GPU load and temperatures are not published to the dashboard", | Configuration field | Sets reason to "CPU / GPU load and temperatures are not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "network": { | Configuration field | Sets network to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "source": "robot DDS traffic", | Configuration field | Sets source to "robot DDS traffic",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "reason": "No robot DDS traffic on this network", | Configuration field | Sets reason to "No robot DDS traffic on this network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "key": "odometry", | Configuration field | Sets key to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "label": "Odometry", | Configuration field | Sets label to "Odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "source": "/odometer_state", | Configuration field | Sets source to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "reason": "No data on /odometer_state", | Configuration field | Sets reason to "No data on /odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | "contact": { | Configuration field | Sets contact to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "key": "contact", | Configuration field | Sets key to "contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "label": "Contact", | Configuration field | Sets label to "Contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "reason": "No foot-contact or force / torque topic in the Booster ROS 2 interface", | Configuration field | Sets reason to "No foot-contact or force / torque topic in the Booster ROS 2 interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | "cameras": { | Configuration field | Sets cameras to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "key": "cameras", | Configuration field | Sets key to "cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "label": "Cameras", | Configuration field | Sets label to "Cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "reason": "Camera streams are not integrated yet (Perception)", | Configuration field | Sets reason to "Camera streams are not integrated yet (Perception)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "devices": [ | Configuration field | Sets devices to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "Head stereo camera", | Statement / continuation | Contributes "Head stereo camera", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | "Waist stereo camera" | Statement / continuation | Contributes "Waist stereo camera" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | "depth": { | Configuration field | Sets depth to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "label": "Depth", | Configuration field | Sets label to "Depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "reason": "No depth stream is integrated", | Configuration field | Sets reason to "No depth stream is integrated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | "lidar": { | Configuration field | Sets lidar to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "key": "lidar", | Configuration field | Sets key to "lidar",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "label": "LiDAR", | Configuration field | Sets label to "LiDAR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "reason": "No LiDAR configured (optional equipment)", | Configuration field | Sets reason to "No LiDAR configured (optional equipment)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | "audio": { | Configuration field | Sets audio to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "label": "Microphones / audio", | Configuration field | Sets label to "Microphones / audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "reason": "The microphone is not a sensor reading: listen to it in the Microphone panel (robot audio service, on demand)", | Configuration field | Sets reason to "The microphone is not a sensor reading: listen to it in the Microphone panel (robot audio service, on demand)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | "robot_specific": [ | Configuration field | Sets robot_specific to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | "key": "fall_detection", | Configuration field | Sets key to "fall_detection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "label": "Fall detection", | Configuration field | Sets label to "Fall detection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "detail": "No data on /fall_down", | Configuration field | Sets detail to "No data on /fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "source": "/fall_down", | Configuration field | Sets source to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "origin": "ROBOT" | Configuration field | Sets origin to "ROBOT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | "sources": [ | Configuration field | Sets sources to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | "key": "low_state", | Configuration field | Sets key to "low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "name": "/low_state", | Configuration field | Sets name to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "key": "robot_states", | Configuration field | Sets key to "robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "name": "/robot_states", | Configuration field | Sets name to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | "key": "odometer", | Configuration field | Sets key to "odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "name": "/odometer_state", | Configuration field | Sets name to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 | "key": "fall_down", | Configuration field | Sets key to "fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "name": "/fall_down", | Configuration field | Sets name to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "state": "NO_DATA", | Configuration field | Sets state to "NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "booster_t2": { | Configuration field | Sets booster_t2 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "joint_layout": null, | Configuration field | Sets joint_layout to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "motors": null | Configuration field | Sets motors to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

