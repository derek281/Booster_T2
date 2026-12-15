# Source atlas · Part 70

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_069.md) · [Next part](part_071.md)

<a id="f-3bb6d2bd616a84"></a>

#### 10.750 Booster_T2/docs/section05/b1_loco_api.txt

- Package and format — · text · mode depends on caller. 1812 lines.
- Role b1 loco api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__
    3  
    4  #include <string>
    5  #include <booster/third_party/nlohmann_json/json.hpp>
    6  #include <booster/robot/common/device_info.hpp>
    7  #include <booster/robot/b1/b1_api_const.hpp>
    8  #include <booster/robot/common/entities.hpp>
    9  #include <booster/robot/common/robot_shared.hpp>
   10  
   11  namespace booster {
   12  namespace robot {
   13  namespace b1 {
   14  
   15  /**
   16   * @file b1_loco_api.hpp
   17   * @brief Data types and RPC identifiers for the B1 locomotion service.
   18   *
   19   * This header defines the wire-level request and response objects used by
   20   * B1LocoClient. Parameter objects can be serialized with ToJson() and response
   21   * objects can be populated with FromJson(). Unless stated otherwise, angles are
   22   * expressed in radians, distances in metres, and durations in milliseconds.
   23   *
   24   * @note The JSON conversion functions use nlohmann::json and may throw a
   25   * nlohmann::json::exception when a required field is missing or has an
   26   * incompatible type.
   27   *
   28   * @anchor b1_loco_model_support_matrix
   29   * @par Model support and runtime capability detection
   30   * Unless an operation or option is listed below, supported model: K1 | T1 | T2.
   31   * Some capabilities are selected by the factory software
   32   * configuration and cannot be queried as individual switches through this SDK.
   33   * Applications should use the RPC result: kRpcStatusCodeServerRefused means
   34   * that the capability is disabled for the installed configuration, while
   35   * kRpcStatusCodeStateTransitionFailed means that the requested motion is not
   36   * available from the robot's current state or software graph.
   37   * Hardware-dependent hand operations additionally require the corresponding
   38   * device to be reported by B1LocoClient::GetHands().
   39   *
   40   * @note The current T1_7DofArm factory configuration disables the shared action
   41   * capability used by WaveHand, Handshake, GetUp, GetUpWithMode, LieDown,
   42   * PushUp, and Dance. These calls return kRpcStatusCodeServerRefused, which is
   43   * the application-visible way to detect this configuration.
   44   *
   45   * This table is the authoritative model-capability summary for the B1
   46   * locomotion API. Per-type and per-method documentation links here and retains
   47   * only operation-specific usage or safety information.
   48   *
   49   * | Operation or option | Supported models | Restrictions |
   50   * | --- | --- | --- |
   51   * | RobotMode::kSoccer | K1, T1 | Soccer mode is disabled on T2. |
   52   * | LocoApiId::kWaveHand | K1, T1, T2 | T2 supports start only; a manual stop request is refused. |
   53   * | LocoApiId::kLieDown | K1, T1, T2 | Availability follows the factory action configuration; disabled configurations return kRpcStatusCodeServerRefused. T1 has a lie-down trajectory and T2 has a model-specific trajectory. K1 currently accepts the request, but all of its configured nested-trajectory slots are placeholders; it can return success while commanding a non-lie-down zero-position trajectory. |
   54   * | GetUpVersion::kV1 | K1, T1, T2 | Applies to both get-up operations. |
   55   * | GetUpVersion::kV2 | K1 | Requests using this value are refused on T1 and T2. |
   56   * | LocoApiId::kHandshake | K1, T1, T2 | No model-name gate. A disabled factory action capability returns kRpcStatusCodeServerRefused; an unavailable action transition returns kRpcStatusCodeStateTransitionFailed. The current T1_7DofArm configuration is refused. |
   57   * | Biped hand-planner operations | Configuration-dependent | The current K1 and T1 factory software provides these operations; handlers do not reject other models by name. A missing or unreachable planner action returns kRpcStatusCodeStateTransitionFailed. Dance returns kRpcStatusCodeServerRefused first when the shared action capability is disabled. Stopping an inactive planner returns kRpcStatusCodeBadRequest. |
   58   * | LocoApiId::kPushUp | Configuration-dependent | No public B1LocoClient convenience method. Generic RPC dispatches a model-configured nested trajectory. A disabled action capability returns kRpcStatusCodeServerRefused; an unavailable trajectory can fail or execute a configured placeholder. |
   59   * | LocoApiId::kShoot | Configuration-dependent | No model-name gate. A model without the required reachable motion returns kRpcStatusCodeStateTransitionFailed. |
   60   * | WholeBodyDanceId values 0 through 9 | K1 | T1 supports no whole-body dance IDs. |
   61   * | WholeBodyDanceId::kBowAndArrow, WholeBodyDanceId::kCharlestonDance | T2 | T1 supports no whole-body dance IDs. |
   62   * | Custom trained-trajectory load/activate/unload | K1, T2 | T1 has no trained-trajectory body controller. |
   63   * | EnterWBCGait / ExitWBCGait | Configuration-dependent | No model-name gate. If the configured gait motion is absent or cannot be entered, the call returns kRpcStatusCodeStateTransitionFailed. Current K1 factory software provides the WBC gait path. |
   64   * | Lion-dance operations | Configuration-dependent | The current K1 factory software provides the required motions; handlers do not reject other models by name. A missing or unreachable required motion normally returns kRpcStatusCodeStateTransitionFailed. A failed arm-fix precondition can instead return kRpcStatusCodeInternalServerError. LionDancePrepare can acknowledge an asynchronous intermediate transition before the final pose is entered. |
   65   * | GaitType values | Configuration-dependent | Each value maps to a body control. Current graphs make kHalfBodyHumanlikeGaitV2 broadly available and the other values primarily K1 capabilities; missing controls return kRpcStatusCodeStateTransitionFailed. |
   66   * | VisualKickVersion values | Configuration-dependent | No model-name gate. kV1 requests the base visual-kick path. Where the factory software does not enable the WBC gait path, kV2 falls back to the configured non-WBC path instead of being rejected solely by version. Missing or unreachable motions return kRpcStatusCodeStateTransitionFailed. |
   67   * | LocoApiId::kHandOnChestGreeting | T2 | Requests are rejected on K1 and T1. |
   68   * | LocoApiId::kSwitchHandEndEffectorControlMode | Backend-dependent | The robot-state-manager RPC handler does not implement this ID and returns kRpcStatusCodeBadRequest. The legacy LocoApiService on the same topic does implement it. |
   69   *
   70   * @see B1LocoClient
   71   */
   72  
   73  /** @brief RPC service name used by the B1 locomotion client. */
   74  const std::string LOCO_SERVICE_NAME = "loco";
   75  
   76  /** @brief Version of the B1 locomotion RPC API described by this header. */
   77  const std::string LOCO_API_VERSION = "1.0.0.1";
   78  
   79  /**
   80   * @brief Numeric identifiers for B1 locomotion RPC operations.
   81   *
   82   * Applications normally call the corresponding convenience method on
   83   * B1LocoClient. These identifiers are exposed for users of the generic
   84   * SendApiRequest APIs and for protocol diagnostics.
   85   */
   86  enum class LocoApiId {
   87      kChangeMode = 2000,                       ///< Change mode; soccer mode supported model: K1 | T1.
   88      kMove = 2001,                             ///< Command planar linear and angular velocity.
   89      kRotateHead = 2004,                       ///< Rotate the head to a target pitch and yaw.
   90      kWaveHand = 2005,                         ///< Wave a hand; supported model: K1 | T1 | T2. T2 supports start only.
   91      kRotateHeadWithDirection = 2006,          ///< Rotate the head continuously by direction.
   92      kLieDown = 2007,                          ///< Dispatch model-configured lie-down slot; see the K1 safety warning above.
   93      kGetUp = 2008,                            ///< Get up; supported model: K1 | T1 | T2. Version kV2 supported model: K1.
   94      kMoveHandEndEffector = 2009,              ///< Move one hand end effector; supported model: K1 | T1.
   95      kControlGripper = 2010,                   ///< Control a gripper attached to either hand.
   96      kGetFrameTransform = 2011,                ///< Query a transform between robot frames.
   97      kSwitchHandEndEffectorControlMode = 2012, ///< Legacy-service operation; not handled by robot-state-manager RPC.
   98      kControlDexterousHand = 2013,             ///< Control individual dexterous-hand fingers.
   99      kHandshake = 2015,                        ///< Start or stop a factory-enabled handshake action.
  100      kDance = 2016,                            ///< Run an upper-body dance or gesture; supported model: K1 | T1.
  101      kGetMode = 2017,                          ///< Query the current robot mode.
  102      kGetStatus = 2018,                        ///< Query mode, body-control, and action status.
  103      kPushUp = 2019,                           ///< Generic-RPC-only nested trajectory; B1LocoClient has no PushUp() wrapper.
  104      kPlaySound = 2020,                        ///< Play an audio file on the robot.
  105      kStopSound = 2021,                        ///< Stop the currently playing audio.
  106      kGetRobotInfo = 2022,                     ///< Query robot identity and firmware information.
  107      kStopHandEndEffector = 2023,              ///< Stop hand end-effector motion; supported model: K1 | T1.
  108      kShoot = 2024,                            ///< Request the configured shooting motion; unavailable transitions fail.
  109      kGetUpWithMode = 2025,                    ///< Get up into a mode; see GetUpVersion support.
  110      kZeroTorqueDrag = 2026,                   ///< Enable or disable zero-torque drag; supported model: K1 | T1.
  111      kRecordTrajectory = 2027,                 ///< Start or stop trajectory recording; supported model: K1 | T1.
  112      kReplayTrajectory = 2028,                 ///< Replay a recorded trajectory; supported model: K1 | T1.
  113      kWholeBodyDance = 2029,                   ///< Run a model-specific whole-body trajectory.
  114      kUpperBodyCustomControl = 2030,           ///< Start or stop upper-body custom control.
  115      kResetOdometry = 2031,                    ///< Reset the robot odometry origin.
  116      kLoadCustomTrainedTraj = 2032,            ///< Load a custom trained trajectory; supported model: K1 | T2.
  117      kActivateCustomTrainedTraj = 2033,        ///< Activate a trained trajectory; supported model: K1 | T2.
  118      kUnloadCustomTrainedTraj = 2034,          ///< Unload a trained trajectory; supported model: K1 | T2.
  119      kEnterWBCGait = 2035,                     ///< Enter the configured WBC gait; unavailable transitions fail.
  120      kExitWBCGait = 2036,                      ///< Exit to the configured humanlike gait; unavailable transitions fail.
  121      kMoveDualHandEndEffector = 2037,          ///< Move both hand end effectors; supported model: K1 | T1.
  122      kVisualKick = 2038,                       ///< Run visual kick using configured primary or fallback controls.
  123      kLionDancePrepare = 2039,                 ///< Enter or leave lion-dance preparation; supported model: K1.
  124      kLionDanceStart = 2040,                   ///< Start a lion-dance routine; supported model: K1.
  125      kLionDanceMove = 2041,                    ///< Start or stop lion-dance locomotion; supported model: K1.
  126      kSwitchGait = 2042,                       ///< Select a mapped body control; missing controls fail state transition.
  127      kRotateHeadWithTime = 2043,               ///< Rotate the head over a requested duration.
  128      kGetSensors = 2044,                       ///< Query the configured IMU sensor catalog.
  129      kGetHands = 2045,                         ///< Query the configured hand catalog.
  130      kGetRobotModel = 2046,                    ///< Query the static robot model.
  131      kGetTrainedTrajStatus = 2047,             ///< Query trained-trajectory execution status.
  132      kHandOnChestGreeting = 2050,              ///< Raise or lower the chest greeting; supported model: T2.
  133  };
  134  
  135  /**
  136   * @brief Available humanlike gait implementations.
  137   * @note The RPC handler does not gate these values by model. Each value maps to
  138   * a body control in the active state graph. Current configurations broadly
  139   * provide kHalfBodyHumanlikeGaitV2, while the other values are primarily K1
  140   * capabilities. If the mapped control cannot be selected, the service returns
  141   * kRpcStatusCodeStateTransitionFailed.
  142   */
  143  enum class GaitType {
  144      kWholeBodyHumanlikeGait = 0,   ///< Whole-body gait currently configured primarily on K1.
  145      kHalfBodyHumanlikeGait = 1,    ///< Legacy half-body gait currently configured primarily on K1.
  146      kHalfBodyHumanlikeGaitV2 = 2,  ///< Updated half-body gait broadly available in current configurations.
  147      kWholeBodyHumanlikeGaitV2 = 3, ///< Updated whole-body gait currently configured primarily on K1.
  148  };
  149  
  150  /**
  151   * @brief Request payload for rotating the head to a target orientation.
  152   *
  153   * The target is expressed as pitch and yaw angles relative to the robot's
  154   * neutral head orientation.
  155   */
  156  class RotateHeadParameter {
  157  public:
  158      /** @brief Constructs an empty payload; members are not initialized. */
  159      RotateHeadParameter() = default;
  160  
  161      /**
  162       * @brief Constructs a head-rotation request.
  163       * @param pitch Target pitch angle in radians.
  164       * @param yaw Target yaw angle in radians.
  165       */
  166      RotateHeadParameter(float pitch, float yaw) :
  167          pitch_(pitch),
  168          yaw_(yaw) {
  169      }
  170  
  171  public:
  172      /**
  173       * @brief Populates this request from a JSON object.
  174       * @param json JSON object containing numeric `pitch` and `yaw` fields.
  175       */
  176      void FromJson(nlohmann::json &json) {
  177          pitch_ = json["pitch"];
  178          yaw_ = json["yaw"];
  179      }
  180  
  181      /**
  182       * @brief Serializes this request to its RPC JSON representation.
  183       * @return JSON object containing `pitch` and `yaw`.
  184       */
  185      nlohmann::json ToJson() const {
  186          nlohmann::json json;
  187          json["pitch"] = pitch_;
  188          json["yaw"] = yaw_;
  189          return json;
  190      }
  191  
  192  public:
  193      float pitch_; ///< Target pitch angle in radians.
  194      float yaw_;   ///< Target yaw angle in radians.
  195  };
  196  
  197  /** @brief Request payload for timed head rotation. */
  198  class RotateHeadWithTimeParameter {
  199  public:
  200      /** @brief Constructs an empty payload; members are not initialized. */
  201      RotateHeadWithTimeParameter() = default;
  202  
  203      /**
  204       * @brief Constructs a timed head-rotation request.
  205       * @param pitch Target pitch angle in radians.
  206       * @param yaw Target yaw angle in radians.
  207       * @param time_millis Time allowed to reach the target, in milliseconds.
  208       */
  209      RotateHeadWithTimeParameter(float pitch, float yaw, int time_millis) :
  210          pitch_(pitch),
  211          yaw_(yaw),
  212          time_millis_(time_millis) {
  213      }
  214  
  215  public:
  216      /**
  217       * @brief Populates this request from JSON.
  218       * @param json JSON object containing `pitch`, `yaw`, and `time_millis`.
  219       */
  220      void FromJson(nlohmann::json &json) {
  221          pitch_ = json["pitch"];
  222          yaw_ = json["yaw"];
  223          time_millis_ = json["time_millis"];
  224      }
  225  
  226      /**
  227       * @brief Serializes this request to JSON.
  228       * @return JSON object containing the target angles and duration.
  229       */
  230      nlohmann::json ToJson() const {
  231          nlohmann::json json;
  232  
  233          json["pitch"] = pitch_;
  234          json["yaw"] = yaw_;
  235          json["time_millis"] = time_millis_;
  236          return json;
  237      }
  238  
  239  public:
  240      float pitch_;    ///< Target pitch angle in radians.
  241      float yaw_;      ///< Target yaw angle in radians.
  242      int time_millis_; ///< Requested motion duration in milliseconds.
  243  };
  244  
  245  /**
  246   * @brief Request payload for changing the robot operating mode.
  247   * @note Supported model: K1 | T1 | T2
  248   * @note RobotMode::kSoccer supported model: K1 | T1
  249   */
  250  class ChangeModeParameter {
  251  public:
  252      /** @brief Constructs an empty payload; mode_ is not initialized. */
  253      ChangeModeParameter() = default;
  254  
  255      /** @brief Constructs a mode-change request. @param mode Target robot mode. */
  256      ChangeModeParameter(booster::robot::RobotMode mode) :
  257          mode_(mode) {
  258      }
  259  
  260  public:
  261      /** @brief Populates this request from a JSON `mode` value. @param json Source JSON object. */
  262      void FromJson(nlohmann::json &json) {
  263          mode_ = static_cast<booster::robot::RobotMode>(json["mode"]);
  264      }
  265  
  266      /** @brief Serializes the target mode. @return JSON object containing integer field `mode`. */
  267      nlohmann::json ToJson() const {
  268          nlohmann::json json;
  269          json["mode"] = static_cast<int>(mode_);
  270          return json;
  271      }
  272  
  273  public:
  274      booster::robot::RobotMode mode_; ///< Target robot operating mode.
  275  };
  276  
  277  /**
  278   * @brief Request payload for selecting a humanlike gait implementation.
  279   * @note Availability is determined by the selected GaitType value and the
  280   * active robot software configuration.
  281   */
  282  class SwitchGaitParameter {
  283  public:
  284      /** @brief Constructs a request for the default whole-body gait. */
  285      SwitchGaitParameter() = default;
  286  
  287      /** @brief Constructs a gait-switch request. @param gait_type Target gait implementation. */
  288      SwitchGaitParameter(GaitType gait_type) :
  289          gait_type_(gait_type) {
  290      }
  291  
  292  public:
  293      /** @brief Populates this request from JSON field `gait_type`. @param json Source JSON object. */
  294      void FromJson(nlohmann::json &json) {
  295          gait_type_ = static_cast<GaitType>(json["gait_type"]);
  296      }
  297  
  298      /** @brief Serializes the gait selection. @return JSON object containing `gait_type`. */
  299      nlohmann::json ToJson() const {
  300          nlohmann::json json;
  301          json["gait_type"] = static_cast<int>(gait_type_);
  302          return json;
  303      }
  304  
  305  public:
  306      GaitType gait_type_ = GaitType::kWholeBodyHumanlikeGait; ///< Target gait implementation.
  307  };
  308  
  309  /** @brief Response payload returned by the get-mode operation. */
  310  class GetModeResponse {
  311  public:
  312      /** @brief Constructs an empty response; mode_ is not initialized. */
  313      GetModeResponse() = default;
  314  
  315  public:
  316      /** @brief Parses the response JSON field `mode`. @param json Source JSON object. */
  317      void FromJson(nlohmann::json &json) {
  318          mode_ = static_cast<booster::robot::RobotMode>(json["mode"]);
  319      }
  320  
  321      /** @brief Serializes this response. @return JSON object containing integer field `mode`. */
  322      nlohmann::json ToJson() const {
  323          nlohmann::json json;
  324          json["mode"] = static_cast<int>(mode_);
  325          return json;
  326      }
  327  
  328  public:
  329      booster::robot::RobotMode mode_; ///< Current robot operating mode.
  330  };
  331  
  332  /**
  333   * @brief Response payload describing the robot's current locomotion status.
  334   *
  335   * The response reports the active operating mode, body controller, and any
  336   * currently executing high-level actions.
  337   */
  338  class GetStatusResponse {
  339  public:
  340      /** @brief Constructs an empty response; scalar members are not initialized. */
  341      GetStatusResponse() = default;
  342  
  343      /**
  344       * @brief Populates this response from JSON.
  345       * @param json JSON object containing `current_mode`, `current_body_control`,
  346       * and an array named `current_actions`.
  347       */
  348      void FromJson(nlohmann::json &json) {
  349          current_mode_ = static_cast<booster::robot::RobotMode>(json["current_mode"]);
  350          current_body_control_ = static_cast<booster::robot::BodyControl>(json["current_body_control"]);
  351          std::vector<booster::robot::Action> actions_vec;
  352          for (const auto &item : json["current_actions"]) {
  353              actions_vec.push_back(static_cast<booster::robot::Action>(item));
  354          }
  355          current_actions_ = std::move(actions_vec);
  356      }
  357  
  358      /**
  359       * @brief Serializes this status response.
  360       * @return JSON object containing mode, body-control, and action values.
  361       */
  362      nlohmann::json ToJson() const {
  363          nlohmann::json json;
  364          json["current_mode"] = static_cast<int>(current_mode_);
  365          json["current_body_control"] = static_cast<int>(current_body_control_);
  366          std::vector<int> actions_int_vec;
  367          for (const auto &action : current_actions_) {
  368              actions_int_vec.push_back(static_cast<int>(action));
  369          }
  370          json["current_actions"] = actions_int_vec;
  371          return json;
  372      }
  373  
  374  public:
  375      booster::robot::RobotMode current_mode_; ///< Current robot operating mode.
  376      booster::robot::BodyControl current_body_control_; ///< Active body-control implementation.
  377      std::vector<booster::robot::Action> current_actions_; ///< High-level actions currently running.
  378  };
  379  
  380  /** @brief Response payload containing robot identity and firmware metadata. */
  381  class GetRobotInfoResponse {
  382  public:
  383      /** @brief Constructs an empty robot-information response. */
  384      GetRobotInfoResponse() = default;
  385  
  386      /**
  387       * @brief Populates all robot-information fields from JSON.
  388       * @param json JSON object containing `name`, `nickname`, `version`, `model`,
  389       * `serial_number`, `edition`, and `region`.
  390       */
  391      void FromJson(nlohmann::json &json) {
  392          name_ = json["name"];
  393          nickname_ = json["nickname"];
  394          version_ = json["version"];
  395          model_ = json["model"];
  396          serial_number_ = json["serial_number"];
  397          edition_ = json["edition"];
  398          region_ = json["region"];
  399      }
  400  
  401      /** @brief Serializes all robot-information fields. @return Robot-information JSON object. */
  402      nlohmann::json ToJson() const {
  403          nlohmann::json json;
  404          json["name"] = name_;
  405          json["nickname"] = nickname_;
  406          json["version"] = version_;
  407          json["model"] = model_;
  408          json["serial_number"] = serial_number_;
  409          json["edition"] = edition_;
  410          json["region"] = region_;
  411          return json;
  412      }
  413  
  414  public:
  415      std::string name_;          ///< Official robot name.
  416      std::string nickname_;      ///< User-defined nickname configured in the Booster mobile app.
  417      std::string version_;       ///< Robot firmware version.
  418      std::string model_;         ///< Robot model name.
  419      std::string serial_number_; ///< Robot serial number.
  420      std::string edition_;       ///< Product edition, for example `K1 ...` or `T1 ...`.
  421      std::string region_;        ///< Product region, for example `CN` or `Global`.
  422  };
  423  
  424  /** @brief Request payload for planar robot velocity control. */
  425  class MoveParameter {
  426  public:
  427      /** @brief Constructs an empty payload; velocity members are not initialized. */
  428      MoveParameter() = default;
  429  
  430      /**
  431       * @brief Constructs a planar velocity request.
  432       * @param vx Forward linear velocity in metres per second.
  433       * @param vy Lateral linear velocity in metres per second.
  434       * @param vyaw Yaw angular velocity in radians per second.
  435       */
  436      MoveParameter(float vx, float vy, float vyaw) :
  437          vx_(vx),
  438          vy_(vy),
  439          vyaw_(vyaw) {
  440      }
  441  
  442  public:
  443      /**
  444       * @brief Populates this request from JSON.
  445       * @param json JSON object containing numeric `vx`, `vy`, and `vyaw` fields.
  446       */
  447      void FromJson(nlohmann::json &json) {
  448          vx_ = json["vx"];
  449          vy_ = json["vy"];
  450          vyaw_ = json["vyaw"];
  451      }
  452  
  453      /** @brief Serializes the velocity command. @return JSON object containing `vx`, `vy`, and `vyaw`. */
  454      nlohmann::json ToJson() const {
  455          nlohmann::json json;
  456          json["vx"] = vx_;
  457          json["vy"] = vy_;
  458          json["vyaw"] = vyaw_;
  459          return json;
  460      }
  461  
  462  public:
  463      float vx_;   ///< Forward linear velocity in metres per second.
  464      float vy_;   ///< Lateral linear velocity in metres per second.
  465      float vyaw_; ///< Yaw angular velocity in radians per second.
  466  };
  467  
  468  /**
  469   * @brief Request payload for continuous, direction-based head rotation.
  470   *
  471   * Each direction is conventionally one of `-1`, `0`, or `1`. A zero value
  472   * stops motion about that axis. See B1LocoClient::RotateHeadWithDirection() for
  473   * the direction mapping used by the client API.
  474   */
  475  class RotateHeadWithDirectionParameter {
  476  public:
  477      /** @brief Constructs an empty payload; members are not initialized. */
  478      RotateHeadWithDirectionParameter() = default;
  479  
  480      /**
  481       * @brief Constructs a direction-based head request.
  482       * @param pitch_direction Pitch-axis direction (`-1`, `0`, or `1`).
  483       * @param yaw_direction Yaw-axis direction (`-1`, `0`, or `1`).
  484       */
  485      RotateHeadWithDirectionParameter(int pitch_direction, int yaw_direction) :
  486          pitch_direction_(pitch_direction),
  487          yaw_direction_(yaw_direction) {
  488      }
  489  
  490  public:
  491      /** @brief Populates this request from JSON. @param json Source object with both direction fields. */
  492      void FromJson(nlohmann::json &json) {
  493          pitch_direction_ = json["pitch_direction"];
  494          yaw_direction_ = json["yaw_direction"];
  495      }
  496  
  497      /** @brief Serializes both direction fields. @return Direction-control JSON object. */
  498      nlohmann::json ToJson() const {
  499          nlohmann::json json;
  500          json["pitch_direction"] = pitch_direction_;
  501          json["yaw_direction"] = yaw_direction_;
  502          return json;
  503      }
  504  
  505  public:
  506      int pitch_direction_; ///< Pitch-axis direction command (`-1`, `0`, or `1`).
  507      int yaw_direction_;   ///< Yaw-axis direction command (`-1`, `0`, or `1`).
  508  };
  509  
  510  /**
  511   * @brief Available implementations of the automatic get-up behavior.
  512   * @note Supported model: K1 | T1 | T2
  513   * @note GetUpVersion::kV2 supported model: K1
  514   */
  515  enum class GetUpVersion {
  516      kV1 = 0, ///< Initial/base get-up behavior; supported model: K1 | T1 | T2.
  517      kV2 = 1, ///< BMM get-up behavior; supported model: K1.
  518  };
  519  
  520  /**
  521   * @brief Request payload for automatic get-up.
  522   * @note Supported model: K1 | T1 | T2
  523   * @note GetUpVersion::kV2 supported model: K1
  524   */
  525  class GetUpParameter {
  526  public:
  527      /** @brief Constructs a request using GetUpVersion::kV1. */
  528      GetUpParameter() = default;
  529  
  530      /** @brief Constructs a get-up request. @param version Behavior implementation to run. */
  531      GetUpParameter(GetUpVersion version) :
  532          version_(version) {
  533      }
  534  
  535  public:
  536      /**
  537       * @brief Populates this request from JSON.
  538       * @param json Source JSON object. Missing `version` defaults to GetUpVersion::kV1.
  539       */
  540      void FromJson(nlohmann::json &json) {
  541          if (json.contains("version")) {
  542              version_ = static_cast<GetUpVersion>(json["version"]);
  543          } else {
  544              version_ = GetUpVersion::kV1;
  545          }
  546      }
  547  
  548      /** @brief Serializes the behavior version. @return JSON object containing `version`. */
  549      nlohmann::json ToJson() const {
  550          nlohmann::json json;
  551          json["version"] = static_cast<int>(version_);
  552          return json;
  553      }
  554  
  555  public:
  556      GetUpVersion version_ = GetUpVersion::kV1; ///< Get-up behavior implementation.
  557  };
  558  
  559  /**
  560   * @brief Request payload for getting up and entering a requested robot mode.
  561   * @note Supported model: K1 | T1 | T2
  562   * @note GetUpVersion::kV2 supported model: K1
  563   * @note T2 supports kV1 with walking mode, but soccer mode is disabled on T2.
  564   */
  565  class GetUpWithModeParameter {
  566  public:
  567      /**
  568       * @brief Constructs an empty request.
  569       *
  570       * The mode defaults to RobotMode::kUnknown and the behavior defaults to
  571       * GetUpVersion::kV1.
  572       */
  573      GetUpWithModeParameter() = default;
  574  
  575      /**
  576       * @brief Constructs a get-up request with a post-action mode.
  577       * @param mode Mode to enter after getting up, normally walking or soccer.
  578       * @param version Get-up behavior implementation.
  579       */
  580      GetUpWithModeParameter(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) :
  581          mode_(mode), version_(version) {
  582      }
  583  
  584  public:
  585      /**
  586       * @brief Populates this request from JSON.
  587       * @param json Object containing `mode`; missing `version` defaults to kV1.
  588       */
  589      void FromJson(nlohmann::json &json) {
  590          mode_ = static_cast<booster::robot::RobotMode>(json["mode"]);
  591          if (json.contains("version")) {
  592              version_ = static_cast<GetUpVersion>(json["version"]);
  593          } else {
  594              version_ = GetUpVersion::kV1;
  595          }
  596      }
  597      /** @brief Serializes the target mode and behavior version. @return Request JSON object. */
  598      nlohmann::json ToJson() const {
  599          nlohmann::json json;
  600          json["mode"] = static_cast<int>(mode_);
  601          json["version"] = static_cast<int>(version_);
  602          return json;
  603      }
  604  
  605  public:
  606      booster::robot::RobotMode mode_ = booster::robot::RobotMode::kUnknown; ///< Mode entered after get-up.
  607      GetUpVersion version_ = GetUpVersion::kV1; ///< Get-up behavior implementation.
  608  };
  609  
  610  /**
  611   * @brief Request payload for starting or stopping the hand-waving action.
  612   * @note Supported model: K1 | T1 | T2
  613   * @note Start and stop supported model: K1 | T1
  614   * @note T2 supports start only; a manual stop request is refused because its
  615   * built-in trajectory completes automatically.
  616   */
  617  class WaveHandParameter {
  618  public:
  619      /** @brief Constructs an empty payload; members are not initialized. */
  620      WaveHandParameter() = default;
  621  
  622      /**
  623       * @brief Constructs a hand-waving request.
  624       * @param hand_index Hand that performs the action.
  625       * @param hand_action Action command, normally open to start or close to stop.
  626       */
  627      WaveHandParameter(HandIndex hand_index, HandAction hand_action) :
  628          hand_index_(hand_index), hand_action_(hand_action) {
  629      }
  630  
  631  public:
  632      /** @brief Populates this request from JSON. @param json Object containing `hand_index` and `hand_action`. */
  633      void FromJson(nlohmann::json &json) {
  634          hand_index_ = static_cast<HandIndex>(json["hand_index"]);
  635          hand_action_ = static_cast<HandAction>(json["hand_action"]);
  636      }
  637  
  638      /** @brief Serializes this request. @return JSON object containing the hand and action values. */
  639      nlohmann::json ToJson() const {
  640          nlohmann::json json;
  641          json["hand_index"] = static_cast<int>(hand_index_);
  642          json["hand_action"] = static_cast<int>(hand_action_);
  643          return json;
  644      }
  645  
  646  public:
  647      HandIndex hand_index_;   ///< Hand that performs the wave.
  648      HandAction hand_action_; ///< Command that starts or stops the action.
  649  };
  650  
  651  /**
  652   * @brief Request payload for starting or stopping the handshake action.
  653   * @note The robot-state-manager handler has no model-name gate. A factory
  654   * configuration with this action capability disabled, including the current
  655   * T1_7DofArm configuration, returns kRpcStatusCodeServerRefused. An unavailable
  656   * action transition returns kRpcStatusCodeStateTransitionFailed.
  657   * @see @ref b1_loco_model_support_matrix
  658   */
  659  class HandshakeParameter {
  660  public:
  661      /** @brief Constructs an empty payload; hand_action_ is not initialized. */
  662      HandshakeParameter() = default;
  663  
  664      /** @brief Constructs a handshake request. @param hand_action Command that starts or stops the action. */
  665      HandshakeParameter(HandAction hand_action) :
  666          hand_action_(hand_action) {
  667      }
  668  
  669  public:
  670      /** @brief Populates this request from JSON field `hand_action`. @param json Source JSON object. */
  671      void FromJson(nlohmann::json &json) {
  672          hand_action_ = static_cast<HandAction>(json["hand_action"]);
  673      }
  674  
  675      /** @brief Serializes the handshake command. @return JSON object containing `hand_action`. */
  676      nlohmann::json ToJson() const {
  677          nlohmann::json json;
  678          json["hand_action"] = static_cast<int>(hand_action_);
  679          return json;
  680      }
  681  
  682  public:
  683      HandAction hand_action_; ///< Command that starts or stops the handshake action.
  684  };
  685  
  686  /**
  687   * @brief Request payload for the hand-on-chest greeting pose.
  688   * @note Supported model: T2
  689   * @note Lowering the hand requires the raised greeting trajectory to be active.
  690   */
  691  class HandOnChestGreetingParameter {
  692  public:
  693      /** @brief Constructs a request that leaves the hand lowered. */
  694      HandOnChestGreetingParameter() = default;
  695  
  696      /** @brief Constructs a greeting request. @param up `true` to raise the hand; `false` to lower it. */
  697      HandOnChestGreetingParameter(bool up) :
  698          up_(up) {
  699      }
  700  
  701  public:
  702      /** @brief Populates this request from JSON field `up`. @param json Source JSON object. */
  703      void FromJson(nlohmann::json &json) {
  704          up_ = json["up"];
  705      }
  706  
  707      /** @brief Serializes the greeting command. @return JSON object containing `up`. */
  708      nlohmann::json ToJson() const {
  709          nlohmann::json json;
  710          json["up"] = up_;
  711          return json;
  712      }
  713  
  714  public:
  715      bool up_ = false; ///< Whether the hand should be raised to the chest.
  716  };
  717  
  718  /**
  719   * @brief Request payload for moving one hand end effector.
  720   *
  721   * Target and auxiliary postures are expressed in the robot base/torso frame.
  722   * The auxiliary posture, when present, defines a point on an arc trajectory.
  723   * The `new_version` flag selects the corrected orientation semantics used by
  724   * B1LocoClient::MoveHandEndEffectorV2().
  725   *
  726   * @note Supported model: K1 | T1
  727   */
  728  class MoveHandEndEffectorParameter {
  729  public:
  730      /** @brief Constructs an empty request with a 1000 ms default duration. */
  731      MoveHandEndEffectorParameter() = default;
  732  
  733      /**
  734       * @brief Constructs a request without an auxiliary posture.
  735       * @param target_posture Target position and orientation in the base frame.
  736       * @param time_millis Requested motion duration in milliseconds.
  737       * @param hand_index Hand end effector to move.
  738       * @deprecated This constructor selects the legacy orientation behavior.
  739       * Use the overload with `new_version` set to `true` for new integrations.
  740       */
  741      MoveHandEndEffectorParameter(
  742          const Posture &target_posture,
  743          int time_millis,
  744          HandIndex hand_index) :
  745          target_posture_(target_posture),
  746          time_millis_(time_millis),
  747          hand_index_(hand_index) {
  748          has_aux_ = false;
  749      }
  750      /**
  751       * @brief Constructs a request with an auxiliary trajectory posture.
  752       * @param target_posture Target position and orientation in the base frame.
  753       * @param aux_posture Auxiliary posture on the end-effector motion arc.
  754       * @param time_millis Requested motion duration in milliseconds.
  755       * @param hand_index Hand end effector to move.
  756       */
  757      MoveHandEndEffectorParameter(
  758          const Posture &target_posture,
  759          const Posture &aux_posture,
  760          int time_millis,
  761          HandIndex hand_index) :
  762          target_posture_(target_posture),
  763          aux_posture_(aux_posture),
  764          time_millis_(time_millis),
  765          hand_index_(hand_index) {
  766          has_aux_ = true;
  767      }
  768      /**
  769       * @brief Constructs a request and explicitly selects orientation semantics.
  770       * @param target_posture Target position and orientation in the base frame.
  771       * @param time_millis Requested motion duration in milliseconds.
  772       * @param hand_index Hand end effector to move.
  773       * @param new_version `true` for corrected V2 orientation semantics;
  774       * `false` for legacy behavior.
  775       */
  776      MoveHandEndEffectorParameter(
  777          const Posture &target_posture,
  778          int time_millis,
  779          HandIndex hand_index,
  780          bool new_version) :
  781          target_posture_(target_posture),
  782          time_millis_(time_millis),
  783          hand_index_(hand_index),
  784          new_version_(new_version) {
  785          has_aux_ = false;
  786      }
  787  
  788  public:
  789      /**
  790       * @brief Populates this request from JSON.
  791       * @param json Object containing `target_posture`, `time_millis`,
  792       * `hand_index`, `has_aux`, and `new_version`. `aux_posture` is required
  793       * when `has_aux` is `true`.
  794       */
  795      void FromJson(nlohmann::json &json) {
  796          target_posture_.FromJson(json["target_posture"]);
  797          has_aux_ = json["has_aux"];
  798          if (has_aux_) {
  799              aux_posture_.FromJson(json["aux_posture"]);
  800          }
  801          time_millis_ = json["time_millis"];
  802          hand_index_ = static_cast<HandIndex>(json["hand_index"]);
  803          new_version_ = json["new_version"];
  804      }
  805  
  806      /**
  807       * @brief Serializes this end-effector motion request.
  808       * @return JSON object containing the target and optional auxiliary posture.
  809       */
  810      nlohmann::json ToJson() const {
  811          nlohmann::json json;
  812          json["target_posture"] = target_posture_.ToJson();
  813          if (has_aux_) {
  814              json["aux_posture"] = aux_posture_.ToJson();
  815          }
  816          json["time_millis"] = time_millis_;
  817          json["hand_index"] = static_cast<int>(hand_index_);
  818          json["has_aux"] = has_aux_;
  819          json["new_version"] = new_version_;
  820          return json;
  821      }
  822  
  823  public:
  824      Posture target_posture_;    ///< Target posture in the base/torso frame.
  825      Posture aux_posture_;       ///< Optional posture on the motion arc.
  826      int time_millis_ = 1000;    ///< Requested motion duration in milliseconds.
  827      HandIndex hand_index_;      ///< Hand end effector to move.
  828      bool has_aux_ = false;      ///< Whether aux_posture_ is included in the request.
  829      bool new_version_ = false;  ///< Whether corrected V2 orientation semantics are used.
  830  };
  831  
  832  /** @brief Control laws supported by compatible grippers. */
  833  enum class GripperControlMode {
  834      kPosition = 0, ///< Position control. Motion stops at the target position or
  835                     ///< when the configured reaction-force threshold is reached.
  836      kForce = 1     ///< Force control. If the target position is not reached, the
  837                     ///< gripper keeps applying the configured force.
  838  };
  839  
  840  /**
  841   * @brief Scaled position, force, and speed parameters for a gripper.
  842   *
  843   * Values are device-specific scaling factors rather than portable SI units.
  844   * Convert them according to the specifications of the installed gripper.
  845   *
  846   * For the Inspire EG2-4C2 gripper:
  847   * - Position `0..1000` maps to an opening of approximately `0..77 mm`.
  848   * - Force `0..1000` maps to approximately `0..2 kg`.
  849   * - Speed `0..1000` is dimensionless; the vendor specifies no absolute unit.
  850   *
  851   * The commonly accepted command ranges are position `0..1000`, force
  852   * `50..1000`, and speed `1..1000`.
  853   */
  854  class GripperMotionParameter {
  855  public:
  856      /** @brief Constructs a motion parameter with all values set to zero. */
  857      GripperMotionParameter() = default;
  858  
  859      /**
  860       * @brief Constructs a gripper motion parameter.
  861       * @param position Scaled target opening.
  862       * @param force Scaled force or reaction-force threshold.
  863       * @param speed Scaled opening/closing speed.
  864       */
  865      GripperMotionParameter(const int32_t position, const int32_t force, const int32_t speed) :
  866          position_(position), force_(force), speed_(speed) {
  867      }
  868  
  869      /** @brief Populates this parameter from JSON. @param json Object containing all three scale values. */
  870      void FromJson(nlohmann::json &json) {
  871          position_ = json["position"];
  872          force_ = json["force"];
  873          speed_ = json["speed"];
  874      }
  875  
  876      /** @brief Serializes the scale values. @return JSON object with `position`, `force`, and `speed`. */
  877      nlohmann::json ToJson() const {
  878          nlohmann::json json;
  879          json["position"] = position_;
  880          json["force"] = force_;
  881          json["speed"] = speed_;
  882          return json;
  883      }
  884  
  885  public:
  886      int32_t position_ = 0; ///< Scaled target opening; commonly `0..1000`.
  887      int32_t force_ = 0;    ///< Scaled force value or threshold; commonly `50..1000`.
  888      int32_t speed_ = 0;    ///< Scaled motion speed; commonly `1..1000`.
  889  };
  890  
  891  /**
  892   * @brief Request payload for controlling a gripper on either hand.
  893   * @note Supported model: K1 | T1 | T2
  894   * @note Requires a compatible installed gripper reported by
  895   * B1LocoClient::GetHands(). The request is refused while the robot is in
  896   * damping mode.
  897   */
  898  class ControlGripperParameter {
  899  public:
  900      /** @brief Constructs an empty payload; enum members are not initialized. */
  901      ControlGripperParameter() = default;
  902  
  903      /**
  904       * @brief Constructs a gripper-control request.
  905       * @param motion_param Target position, force, and speed scales.
  906       * @param mode Gripper control law.
  907       * @param hand_index Hand whose gripper is controlled.
  908       */
  909      ControlGripperParameter(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) :
  910          motion_param_(motion_param), mode_(mode), hand_index_(hand_index) {
  911      }
  912  
  913  public:
  914      /** @brief Populates this request from JSON. @param json Source object with motion, mode, and hand fields. */
  915      void FromJson(nlohmann::json &json) {
  916          motion_param_.FromJson(json["motion_param"]);
  917          mode_ = static_cast<GripperControlMode>(json["mode"]);
  918          hand_index_ = static_cast<HandIndex>(json["hand_index"]);
  919      }
  920  
  921      /** @brief Serializes this gripper request. @return Gripper-control JSON object. */
  922      nlohmann::json ToJson() const {
  923          nlohmann::json json;
  924          json["motion_param"] = motion_param_.ToJson();
  925          json["mode"] = static_cast<int>(mode_);
  926          json["hand_index"] = static_cast<int>(hand_index_);
  927          return json;
  928      }
  929  
  930  public:
  931      GripperMotionParameter motion_param_; ///< Target gripper motion parameters.
  932      GripperControlMode mode_;             ///< Selected gripper control law.
  933      HandIndex hand_index_;                ///< Hand whose gripper is controlled.
  934  };
  935  
  936  /**
  937   * @brief Request payload for moving both hand end effectors synchronously.
  938   * @note Supported model: K1 | T1
  939   */
  940  class MoveDualHandEndEffectorParameter {
  941  public:
  942      /** @brief Constructs an empty request with a 1000 ms default duration. */
  943      MoveDualHandEndEffectorParameter() = default;
  944  
  945      /**
  946       * @brief Constructs a synchronized dual-hand request.
  947       * @param left_target_posture Left-hand target in the base/torso frame.
  948       * @param right_target_posture Right-hand target in the base/torso frame.
  949       * @param time_millis Requested motion duration in milliseconds.
  950       */
  951      MoveDualHandEndEffectorParameter(
  952          const Posture &left_target_posture,
  953          const Posture &right_target_posture,
  954          int time_millis) :
  955          left_target_posture_(left_target_posture),
  956          right_target_posture_(right_target_posture),
  957          time_millis_(time_millis) {
  958      }
  959  
  960  public:
  961      /** @brief Populates this request from JSON. @param json Object containing both postures and `time_millis`. */
  962      void FromJson(nlohmann::json &json) {
  963          left_target_posture_.FromJson(json["left_target_posture"]);
  964          right_target_posture_.FromJson(json["right_target_posture"]);
  965          time_millis_ = json["time_millis"];
  966      }
  967  
  968      /** @brief Serializes the synchronized request. @return JSON object containing both targets and duration. */
  969      nlohmann::json ToJson() const {
  970          nlohmann::json json;
  971          json["left_target_posture"] = left_target_posture_.ToJson();
  972          json["right_target_posture"] = right_target_posture_.ToJson();
  973          json["time_millis"] = time_millis_;
  974          return json;
  975      }
  976  
  977  public:
  978      Posture left_target_posture_;  ///< Left-hand target in the base/torso frame.
  979      Posture right_target_posture_; ///< Right-hand target in the base/torso frame.
  980      int time_millis_ = 1000;       ///< Requested synchronized motion duration.
  981  };
  982  
  983  /** @brief Request payload for querying a transform between two robot frames. */
  984  class GetFrameTransformParameter {
  985  public:
  986      /** @brief Constructs an empty payload; frame members are not initialized. */
  987      GetFrameTransformParameter() = default;
  988  
  989      /** @brief Constructs a frame-transform query. @param src Source frame. @param dst Destination frame. */
  990      GetFrameTransformParameter(const Frame &src, const Frame &dst) :
  991          src_(src), dst_(dst) {
  992      }
  993  
  994  public:
  995      /** @brief Populates this query from JSON. @param json Object containing `src` and `dst`. */
  996      void FromJson(nlohmann::json &json) {
  997          src_ = static_cast<Frame>(json["src"]);
  998          dst_ = static_cast<Frame>(json["dst"]);
  999      }
 1000  
 1001      /** @brief Serializes this query. @return JSON object containing source and destination frames. */
 1002      nlohmann::json ToJson() const {
 1003          nlohmann::json json;
 1004          json["src"] = static_cast<int>(src_);
 1005          json["dst"] = static_cast<int>(dst_);
 1006          return json;
 1007      }
 1008  
 1009  public:
 1010      Frame src_; ///< Source coordinate frame.
 1011      Frame dst_; ///< Destination coordinate frame.
 1012  };
 1013  
 1014  /**
 1015   * @brief Legacy-backend request payload for hand end-effector control mode.
 1016   * @deprecated The robot-state-manager RPC handler does not implement this ID
 1017   * and returns kRpcStatusCodeBadRequest. The legacy LocoApiService handler does
 1018   * implement it on the same locomotion topic. New integrations should not rely
 1019   * on the operation unless the active server backend is known.
 1020   */
 1021  class SwitchHandEndEffectorControlModeParameter {
 1022  public:
 1023      /** @brief Constructs an empty payload; switch_on_ is not initialized. */
 1024      SwitchHandEndEffectorControlModeParameter() = default;
 1025  
 1026      /** @brief Constructs a mode-switch request. @param switch_on `true` to enable end-effector control. */
 1027      SwitchHandEndEffectorControlModeParameter(bool switch_on) :
 1028          switch_on_(switch_on) {
 1029      }
 1030  
 1031  public:
 1032      /** @brief Populates this request from JSON field `switch_on`. @param json Source JSON object. */
 1033      void FromJson(nlohmann::json &json) {
 1034          switch_on_ = json["switch_on"];
 1035      }
 1036  
 1037      /** @brief Serializes the requested state. @return JSON object containing `switch_on`. */
 1038      nlohmann::json ToJson() const {
 1039          nlohmann::json json;
 1040          json["switch_on"] = switch_on_;
 1041          return json;
 1042      }
 1043  
 1044  public:
 1045      bool switch_on_; ///< Whether hand end-effector control should be enabled.
 1046  };
 1047  
 1048  /**
 1049   * @brief Scaled command parameters for one dexterous-hand degree of freedom.
 1050   *
 1051   * The values are device-specific scaling factors. Convert them according to
 1052   * the installed hand's specification.
 1053   *
 1054   * For the Inspire RH56 Dexterous Hand:
 1055   * - `seq` `0..5`: little, ring, middle, index, thumb bend, thumb rotation.
 1056   * - `angle` `0..1000`: normally closed to open. Approximate RH56 physical
 1057   *   ranges are 90 to 165 degrees for thumb rotation, -130 to 53.6 degrees for
 1058   *   thumb bend, and 19 to 176.7 degrees for the other fingers.
 1059   * - `force`: `0..1500` for thumb axes (approximately 0 to 1.5 kg) and
 1060   *   `0..1000` for other fingers (approximately 0 to 1 kg).
 1061   * - `speed` `0..1000`: dimensionless vendor scale.
 1062   */
 1063  class DexterousFingerParameter {
 1064  public:
 1065      /** @brief Constructs an invalid/unselected finger command with zeroed scales. */
 1066      DexterousFingerParameter() = default;
 1067  
 1068      /**
 1069       * @brief Constructs a dexterous-finger command.
 1070       * @param seq Finger/axis sequence number.
 1071       * @param angle Scaled target angle.
 1072       * @param force Scaled target force.
 1073       * @param speed Scaled motion speed.
 1074       */
 1075      DexterousFingerParameter(const int32_t seq, const int32_t angle,
 1076                               const int32_t force, const int32_t speed) :
 1077          seq_(seq),
 1078          angle_(angle),
 1079          force_(force), speed_(speed) {
 1080      }
 1081  
 1082      /** @brief Populates this command from JSON. @param json Object containing `seq`, `angle`, `force`, and `speed`. */
 1083      void FromJson(nlohmann::json &json) {
 1084          seq_ = json["seq"];
 1085          angle_ = json["angle"];
 1086          force_ = json["force"];
 1087          speed_ = json["speed"];
 1088      }
 1089  
 1090      /** @brief Serializes this finger command. @return JSON object containing all scale values. */
 1091      nlohmann::json ToJson() const {
 1092          nlohmann::json json;
 1093          json["seq"] = seq_;
 1094          json["angle"] = angle_;
 1095          json["force"] = force_;
 1096          json["speed"] = speed_;
 1097          return json;
 1098      }
 1099  
 1100  public:
 1101      int32_t seq_ = -1;  ///< Finger/axis sequence number; `-1` means unselected.
 1102      int32_t angle_ = 0; ///< Scaled target angle.
 1103      int32_t force_ = 0; ///< Scaled target force.
 1104      int32_t speed_ = 0; ///< Scaled motion speed.
 1105  };
 1106  
 1107  /**
 1108   * @brief Request payload for controlling a dexterous hand.
 1109   *
 1110   * The request contains one command per controlled finger/axis, the target hand,
 1111   * and the installed hand model.
 1112   *
 1113   * @note Supported model: K1 | T1 | T2
 1114   * @note Requires a compatible installed dexterous hand reported by
 1115   * B1LocoClient::GetHands(). The request is refused while the robot is in
 1116   * damping mode.
 1117   */
 1118  class ControlDexterousHandParameter {
 1119  public:
 1120      /** @brief Constructs an empty payload; enum members are not initialized. */
 1121      ControlDexterousHandParameter() = default;
 1122  
 1123      /**
 1124       * @brief Constructs a dexterous-hand request.
 1125       * @param finger_params Commands for the finger/axes to control.
 1126       * @param hand_index Target hand.
 1127       * @param hand_type Installed dexterous-hand model.
 1128       */
 1129      ControlDexterousHandParameter(
 1130          const std::vector<DexterousFingerParameter> &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHandType::kInspireHand) :
 1131          finger_params_(finger_params),
 1132          hand_index_(hand_index),
 1133          hand_type_(hand_type) {
 1134      }
 1135  
 1136      /**
 1137       * @brief Populates this request from JSON.
 1138       * @param json Object containing `finger_params`, `hand_index`, and `hand_type`.
 1139       * @note Parsed finger commands are appended to finger_params_; clear the
 1140       * vector before calling when reusing an existing object.
 1141       */
 1142      void FromJson(nlohmann::json &json) {
 1143          for (auto &finger_param : json["finger_params"]) {
 1144              DexterousFingerParameter param;
 1145              param.FromJson(finger_param);
 1146              finger_params_.push_back(param);
 1147          }
 1148          hand_index_ = static_cast<HandIndex>(json["hand_index"]);
 1149          hand_type_ = static_cast<BoosterHandType>(json["hand_type"]);
 1150      }
 1151  
 1152      /** @brief Serializes this hand request. @return JSON object containing finger commands and hand metadata. */
 1153      nlohmann::json ToJson() const {
 1154          nlohmann::json json;
 1155          for (auto &finger_param : finger_params_) {
 1156              json["finger_params"].push_back(finger_param.ToJson());
 1157          }
 1158          json["hand_index"] = static_cast<int>(hand_index_);
 1159          json["hand_type"] = static_cast<int>(hand_type_);
 1160          return json;
 1161      }
 1162  
 1163  public:
 1164      std::vector<DexterousFingerParameter> finger_params_; ///< Commands for individual finger/axes.
 1165      HandIndex hand_index_;                                ///< Target left or right hand.
 1166      BoosterHandType hand_type_;                           ///< Installed dexterous-hand model.
 1167  };
 1168  
 1169  /**
 1170   * @brief Identifiers for built-in upper-body dances and gestures.
 1171   * @note Supported model: K1 | T1
 1172   */
 1173  enum class DanceId {
 1174      kNewYear = 0,          ///< New Year dance.
 1175      kNezha = 1,            ///< Nezha dance.
 1176      kTowardsFuture = 2,    ///< Towards Future dance.
 1177      kDabbingGesture = 3,   ///< Dabbing gesture.
 1178      kUltramanGesture = 4,  ///< Ultraman gesture.
 1179      kRespectGesture = 5,   ///< Respect gesture.
 1180      kCheeringGesture = 6,  ///< Cheering gesture.
 1181      kLuckyCatGesture = 7,  ///< Lucky-cat gesture.
 1182      kStop = 1000,          ///< Stop the current upper-body dance or gesture.
 1183  };
 1184  
 1185  /**
 1186   * @brief Request payload for selecting an upper-body dance or gesture.
 1187   * @note Supported model: K1 | T1
 1188   */
 1189  class DanceParameter {
 1190  public:
 1191      /** @brief Constructs an empty payload; dance_id_ is not initialized. */
 1192      DanceParameter() = default;
 1193  
 1194      /** @brief Constructs a dance request. @param dance_id Dance, gesture, or stop command. */
 1195      DanceParameter(DanceId dance_id) :
 1196          dance_id_(dance_id) {
 1197      }
 1198  
 1199  public:
 1200      /** @brief Populates this request from JSON field `dance_id`. @param json Source JSON object. */
 1201      void FromJson(nlohmann::json &json) {
 1202          dance_id_ = json["dance_id"];
 1203      }
 1204  
 1205      /** @brief Serializes the selected dance. @return JSON object containing `dance_id`. */
 1206      nlohmann::json ToJson() const {
 1207          nlohmann::json json;
 1208          json["dance_id"] = dance_id_;
 1209          return json;
 1210      }
 1211  
 1212  public:
 1213      DanceId dance_id_; ///< Dance, gesture, or stop command.
 1214  };
 1215  
 1216  /** @brief Request payload for playing an audio file on the robot. */
 1217  class PlaySoundParameter {
 1218  public:
 1219      /** @brief Constructs a request with an empty file path. */
 1220      PlaySoundParameter() = default;
 1221  
 1222      /** @brief Constructs a sound-playback request. @param sound_file_path Path visible to the robot service. */
 1223      PlaySoundParameter(const std::string &sound_file_path) :
 1224          sound_file_path_(sound_file_path) {
 1225      }
 1226  
 1227      /** @brief Populates this request from JSON field `sound_file_path`. @param json Source JSON object. */
 1228      void FromJson(nlohmann::json &json) {
 1229          sound_file_path_ = json["sound_file_path"];
 1230      }
 1231      /** @brief Serializes the audio file path. @return JSON object containing `sound_file_path`. */
 1232      nlohmann::json ToJson() const {
 1233          nlohmann::json json;
 1234          json["sound_file_path"] = sound_file_path_;
 1235          return json;
 1236      }
 1237  
 1238  private:
 1239      std::string sound_file_path_; ///< Audio file path resolved by the robot service.
 1240  };
 1241  
 1242  /**
 1243   * @brief Request payload for replaying a recorded trajectory file.
 1244   * @note Supported model: K1 | T1
 1245   */
 1246  class ReplayTrajectoryParameter {
 1247  public:
 1248      /** @brief Constructs a request with an empty trajectory path. */
 1249      ReplayTrajectoryParameter() = default;
 1250  
 1251      /** @brief Constructs a replay request. @param traj_file_path Trajectory file path visible to the robot service. */
 1252      ReplayTrajectoryParameter(const std::string &traj_file_path) :
 1253          traj_file_path_(traj_file_path) {
 1254      }
 1255  
 1256      /** @brief Populates this request from JSON field `traj_file_path`. @param json Source JSON object. */
 1257      void FromJson(nlohmann::json &json) {
 1258          traj_file_path_ = json["traj_file_path"];
 1259      }
 1260  
 1261      /** @brief Serializes the trajectory path. @return JSON object containing `traj_file_path`. */
 1262      nlohmann::json ToJson() const {
 1263          nlohmann::json json;
 1264          json["traj_file_path"] = traj_file_path_;
 1265          return json;
 1266      }
 1267  
 1268  private:
 1269      std::string traj_file_path_; ///< Trajectory file path resolved by the robot service.
 1270  };
 1271  
 1272  /**
 1273   * @brief Request payload for enabling or disabling zero-torque drag mode.
 1274   * @note Supported model: K1 | T1
 1275   */
 1276  class ZeroTorqueDragParameter {
 1277  public:
 1278      /** @brief Constructs a request with drag mode disabled. */
 1279      ZeroTorqueDragParameter() = default;
 1280  
 1281      /** @brief Constructs a zero-torque drag request. @param enable `true` to enable drag mode. */
 1282      ZeroTorqueDragParameter(bool enable) :
 1283          enable_(enable) {
 1284      }
 1285  
 1286      /** @brief Populates this request from JSON field `enable`. @param json Source JSON object. */
 1287      void FromJson(nlohmann::json &json) {
 1288          enable_ = json["enable"];
 1289      }
 1290  
 1291      /** @brief Serializes the requested state. @return JSON object containing `enable`. */
 1292      nlohmann::json ToJson() const {
 1293          nlohmann::json json;
 1294          json["enable"] = enable_;
 1295          return json;
 1296      }
 1297  
 1298  private:
 1299      bool enable_ = false; ///< Whether zero-torque drag mode should be enabled.
 1300  };
 1301  
 1302  /**
 1303   * @brief Request payload for starting or stopping trajectory recording.
 1304   * @note Supported model: K1 | T1
 1305   */
 1306  class RecordTrajectoryParameter {
 1307  public:
 1308      /** @brief Constructs a request with recording disabled. */
 1309      RecordTrajectoryParameter() = default;
 1310  
 1311      /** @brief Constructs a recording request. @param enable `true` to start; `false` to stop. */
 1312      RecordTrajectoryParameter(bool enable) :
 1313          enable_(enable) {
 1314      }
 1315  
 1316      /** @brief Populates this request from JSON field `enable`. @param json Source JSON object. */
 1317      void FromJson(nlohmann::json &json) {
 1318          enable_ = json["enable"];
 1319      }
 1320  
 1321      /** @brief Serializes the requested recording state. @return JSON object containing `enable`. */
 1322      nlohmann::json ToJson() const {
 1323          nlohmann::json json;
 1324          json["enable"] = enable_;
 1325          return json;
 1326      }
 1327  
 1328  private:
 1329      bool enable_ = false; ///< Whether trajectory recording should be active.
 1330  };
 1331  
 1332  /**
 1333   * @brief Identifiers for built-in whole-body dance trajectories.
 1334   *
 1335   * @note Supported model: K1 | T2
 1336   * @note Values 0 through 9 supported model: K1
 1337   * @note kBowAndArrow and kCharlestonDance supported model: T2
 1338   */
 1339  enum class WholeBodyDanceId {
 1340      kArbicDance = 0,          ///< Arabic dance trajectory; supported model: K1.
 1341      kMichaelDance1 = 1,       ///< Michael dance, part 1; supported model: K1.
 1342      kMichaelDance2 = 2,       ///< Michael dance, part 2; supported model: K1.
 1343      kMichaelDance3 = 3,       ///< Michael dance, part 3; supported model: K1.
 1344      kBoxingStyleKick = 5,     ///< Boxing-style kick trajectory; supported model: K1.
 1345      kRoundhouseKick = 6,      ///< Roundhouse-kick trajectory; supported model: K1.
 1346      kShanHeGuRenDance = 7,    ///< Shan He Gu Ren dance trajectory; supported model: K1.
 1347      kGaiGeChunFengDance = 8,  ///< Gai Ge Chun Feng dance trajectory; supported model: K1.
 1348      kMichaelDance1And2 = 9,   ///< Combined Michael dance parts 1 and 2; supported model: K1.
 1349      kBowAndArrow = 10,        ///< Bow-and-arrow trajectory; supported model: T2.
 1350      kCharlestonDance = 11,    ///< Charleston dance trajectory; supported model: T2.
 1351  };
 1352  
 1353  /**
 1354   * @brief Request payload for selecting a whole-body dance trajectory.
 1355   * @note Supported model: K1 | T2
 1356   * @note Availability is determined by the selected WholeBodyDanceId value.
 1357   */
 1358  class WholeBodyDanceParameter {
 1359  public:
 1360      /** @brief Constructs an empty payload; dance_id_ is not initialized. */
 1361      WholeBodyDanceParameter() = default;
 1362  
 1363      /** @brief Constructs a whole-body dance request. @param dance_id Trajectory to execute. */
 1364      WholeBodyDanceParameter(WholeBodyDanceId dance_id) :
 1365          dance_id_(dance_id) {
 1366      }
 1367  
 1368  public:
 1369      /** @brief Populates this request from JSON field `dance_id`. @param json Source JSON object. */
 1370      void FromJson(nlohmann::json &json) {
 1371          dance_id_ = json["dance_id"];
 1372      }
 1373  
 1374      /** @brief Serializes the selected trajectory. @return JSON object containing `dance_id`. */
 1375      nlohmann::json ToJson() const {
 1376          nlohmann::json json;
 1377          json["dance_id"] = dance_id_;
 1378          return json;
 1379      }
 1380  
 1381  public:
 1382      WholeBodyDanceId dance_id_; ///< Whole-body trajectory to execute.
 1383  };
 1384  
 1385  /** @brief Request payload for starting or stopping upper-body custom control. */
 1386  class UpperBodyCustomControlParameter {
 1387  public:
 1388      /** @brief Constructs an empty payload; start_ is not initialized. */
 1389      UpperBodyCustomControlParameter() = default;
 1390  
 1391      /** @brief Constructs an upper-body control request. @param start `true` to start; `false` to stop. */
 1392      UpperBodyCustomControlParameter(bool start) :
 1393          start_(start) {
 1394      }
 1395  
 1396      /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */
 1397      void FromJson(nlohmann::json &json) {
 1398          start_ = json["start"];
 1399      }
 1400  
 1401      /** @brief Serializes the requested state. @return JSON object containing `start`. */
 1402      nlohmann::json ToJson() const {
 1403          nlohmann::json json;
 1404          json["start"] = start_;
 1405          return json;
 1406      }
 1407  
 1408  public:
 1409      bool start_; ///< Whether upper-body custom control should be active.
 1410  };
 1411  
 1412  /** @brief Joint-index conventions supported by custom trained models. */
 1413  enum class JointOrder {
 1414      kMuJoCo = 0,  ///< Joint order used by MuJoCo training environments.
 1415      kIsaacLab = 1, ///< Joint order used by Isaac Lab training environments.
 1416  };
 1417  
 1418  /**
 1419   * @brief Per-model control gains and action scales for a trained trajectory.
 1420   *
 1421   * Each vector is ordered according to CustomModel::joint_order_. Multiple
 1422   * entries may be supplied in CustomModel::params_ when the model requires more
 1423   * than one parameter set.
 1424   */
 1425  class CustomModelParams {
 1426  public:
 1427      /** @brief Constructs an empty parameter set. */
 1428      CustomModelParams() = default;
 1429  
 1430      /**
 1431       * @brief Constructs a trained-model parameter set.
 1432       * @param action_scale Per-joint action scaling factors.
 1433       * @param kp Per-joint proportional gains.
 1434       * @param kd Per-joint derivative gains.
 1435       */
 1436      CustomModelParams(const std::vector<double> &action_scale,
 1437                        const std::vector<double> &kp,
 1438                        const std::vector<double> &kd) :
 1439          action_scale_(action_scale),
 1440          kp_(kp), kd_(kd) {
 1441      }
 1442  
 1443      /**
 1444       * @brief Populates fields present in a JSON object.
 1445       * @param json Source object. Missing arrays leave the corresponding member unchanged.
 1446       */
 1447      void FromJson(nlohmann::json &json) {
 1448          if (json.contains("action_scale")) {
 1449              action_scale_ = json["action_scale"].get<std::vector<double>>();
 1450          }
 1451          if (json.contains("kp")) {
 1452              kp_ = json["kp"].get<std::vector<double>>();
 1453          }
 1454          if (json.contains("kd")) {
 1455              kd_ = json["kd"].get<std::vector<double>>();
 1456          }
 1457      }
 1458  
 1459      /** @brief Serializes all model parameters. @return JSON object containing `action_scale`, `kp`, and `kd`. */
 1460      nlohmann::json ToJson() const {
 1461          nlohmann::json json;
 1462          json["action_scale"] = action_scale_;
 1463          json["kp"] = kp_;
 1464          json["kd"] = kd_;
 1465          return json;
 1466      }
 1467  
 1468  public:
 1469      std::vector<double> action_scale_; ///< Per-joint action scaling factors.
 1470      std::vector<double> kp_;           ///< Per-joint proportional gains.
 1471      std::vector<double> kd_;           ///< Per-joint derivative gains.
 1472  };
 1473  
 1474  /** @brief Model file and runtime parameters used by a custom trained trajectory. */
 1475  class CustomModel {
 1476  public:
 1477      /** @brief Constructs an empty model using MuJoCo joint order. */
 1478      CustomModel() = default;
 1479  
 1480      /**
 1481       * @brief Constructs a custom model description.
 1482       * @param file_path Model file path visible to the robot service.
 1483       * @param params One or more control parameter sets.
 1484       * @param joint_order Joint-index convention used by the model and vectors.
 1485       */
 1486      CustomModel(const std::string &file_path,
 1487                  const std::vector<CustomModelParams> &params,
 1488                  JointOrder joint_order) :
 1489          file_path_(file_path),
 1490          params_(params),
 1491          joint_order_(joint_order) {
 1492      }
 1493  
 1494      /**
 1495       * @brief Populates this model from JSON.
 1496       * @param json Object containing `file_path`, optional array `params`, and `joint_order`.
 1497       */
 1498      void FromJson(nlohmann::json &json) {
 1499          file_path_ = json["file_path"];
 1500          params_.clear();
 1501          if (json.contains("params") && json["params"].is_array()) {
 1502              for (auto &item : json["params"]) {
 1503                  CustomModelParams p;
 1504                  p.FromJson(item);
 1505                  params_.push_back(p);
 1506              }
 1507          }
 1508          joint_order_ = static_cast<JointOrder>(json["joint_order"]);
 1509      }
 1510  
 1511      /** @brief Serializes this model description. @return JSON object containing file, parameters, and joint order. */
 1512      nlohmann::json ToJson() const {
 1513          nlohmann::json json;
 1514          json["file_path"] = file_path_;
 1515          json["params"] = nlohmann::json::array();
 1516          for (const auto &p : params_) {
 1517              json["params"].push_back(p.ToJson());
 1518          }
 1519          json["joint_order"] = static_cast<int>(joint_order_);
 1520          return json;
 1521      }
 1522  
 1523  public:
 1524      std::string file_path_;                 ///< Model file path resolved by the robot service.
 1525      std::vector<CustomModelParams> params_; ///< Runtime control parameter sets.
 1526      JointOrder joint_order_ = JointOrder::kMuJoCo; ///< Joint-index convention.
 1527  };
 1528  
 1529  /**
 1530   * @brief Complete load request for a custom trained trajectory and its model.
 1531   * @note Supported model: K1 | T2
 1532   */
 1533  class CustomTrainedTraj {
 1534  public:
 1535      /** @brief Constructs an empty trajectory request. */
 1536      CustomTrainedTraj() = default;
 1537  
 1538      /**
 1539       * @brief Constructs a custom trained-trajectory request.
 1540       * @param traj_file_path Trajectory file path visible to the robot service.
 1541       * @param model Model and control configuration used to replay the trajectory.
 1542       */
 1543      CustomTrainedTraj(const std::string &traj_file_path, const CustomModel &model) :
 1544          traj_file_path_(traj_file_path),
 1545          model_(model) {
 1546      }
 1547  
 1548      /** @brief Populates this request from JSON. @param json Object containing `traj_file_path` and `model`. */
 1549      void FromJson(nlohmann::json &json) {
 1550          traj_file_path_ = json["traj_file_path"];
 1551          model_.FromJson(json["model"]);
 1552      }
 1553  
 1554      /** @brief Serializes the trajectory and model. @return Complete load-request JSON object. */
 1555      nlohmann::json ToJson() const {
 1556          nlohmann::json json;
 1557          json["traj_file_path"] = traj_file_path_;
 1558          json["model"] = model_.ToJson();
 1559          return json;
 1560      }
 1561  
 1562  public:
 1563      std::string traj_file_path_; ///< Trajectory file path resolved by the robot service.
 1564      CustomModel model_;          ///< Model and runtime control configuration.
 1565  };
 1566  
 1567  /**
 1568   * @brief Response returned after loading a custom trained trajectory.
 1569   * @note Supported model: K1 | T2
 1570   */
 1571  class LoadCustomTrainedTrajResponse {
 1572  public:
 1573      /** @brief Constructs an empty response. */
 1574      LoadCustomTrainedTrajResponse() = default;
 1575  
 1576      /** @brief Populates this response from JSON field `tid`. @param json Source JSON object. */
 1577      void FromJson(nlohmann::json &json) {
 1578          tid_ = json["tid"];
 1579      }
 1580  
 1581      /** @brief Serializes the trajectory identifier. @return JSON object containing `tid`. */
 1582      nlohmann::json ToJson() const {
 1583          nlohmann::json json;
 1584          json["tid"] = tid_;
 1585          return json;
 1586      }
 1587  
 1588  public:
 1589      std::string tid_; ///< Service-assigned trajectory identifier, normally a UUID.
 1590  };
 1591  
 1592  /**
 1593   * @brief Request payload that addresses a previously loaded trained trajectory.
 1594   * @note Supported model: K1 | T2
 1595   */
 1596  class CustomTrainedTrajParameter {
 1597  public:
 1598      /** @brief Constructs a request with an empty trajectory identifier. */
 1599      CustomTrainedTrajParameter() = default;
 1600  
 1601      /** @brief Constructs a trajectory-addressing request. @param tid Identifier returned by the load operation. */
 1602      CustomTrainedTrajParameter(const std::string &tid) :
 1603          tid_(tid) {
 1604      }
 1605  
 1606      /** @brief Populates this request from JSON field `tid`. @param json Source JSON object. */
 1607      void FromJson(nlohmann::json &json) {
 1608          tid_ = json["tid"];
 1609      }
 1610  
 1611      /** @brief Serializes the trajectory identifier. @return JSON object containing `tid`. */
 1612      nlohmann::json ToJson() const {
 1613          nlohmann::json json;
 1614          json["tid"] = tid_;
 1615          return json;
 1616      }
 1617  
 1618  public:
 1619      std::string tid_; ///< Identifier of a loaded custom trained trajectory.
 1620  };
 1621  
 1622  /**
 1623   * @brief Response describing trained-trajectory execution state.
 1624   *
 1625   * For a custom trajectory, traj_id_ is the UUID returned by the load operation.
 1626   * For a built-in trajectory, it is a stable public action or dance identifier.
 1627   */
 1628  class GetTrainedTrajStatusResponse {
 1629  public:
 1630      /** @brief Constructs an idle response with an empty trajectory identifier. */
 1631      GetTrainedTrajStatusResponse() = default;
 1632  
 1633      /**
 1634       * @brief Populates this response from JSON.
 1635       * @param json Object containing `status`; missing `traj_id` becomes an empty string.
 1636       */
 1637      void FromJson(nlohmann::json &json) {
 1638          status_ = static_cast<booster::robot::TrainedTrajStatus>(json["status"]);
 1639          traj_id_ = json.value("traj_id", "");
 1640      }
 1641  
 1642      /** @brief Serializes the execution state. @return JSON object containing `status` and `traj_id`. */
 1643      nlohmann::json ToJson() const {
 1644          nlohmann::json json;
 1645          json["status"] = static_cast<int>(status_);
 1646          json["traj_id"] = traj_id_;
 1647          return json;
 1648      }
 1649  
 1650  public:
 1651      booster::robot::TrainedTrajStatus status_ =
 1652          booster::robot::TrainedTrajStatus::kIdle; ///< Current trained-trajectory state.
 1653      std::string traj_id_; ///< Active trajectory ID, or empty when no trajectory is identified.
 1654  };
 1655  
 1656  /**
 1657   * @brief Requested implementations of the visual side-foot kick.
 1658   * @note The server does not reject either value by robot model. kV1 requests
 1659   * the base visual-kick path. kV2 uses the WBC path when enabled by the factory
 1660   * software and otherwise falls back to the configured non-WBC path.
 1661   * Missing or unreachable motions return kRpcStatusCodeStateTransitionFailed.
 1662   * @see @ref b1_loco_model_support_matrix
 1663   */
 1664  enum class VisualKickVersion {
 1665      kV1 = 0, ///< Requests the base visual-kick path.
 1666      kV2 = 1, ///< Uses WBC toggle tasks or the configured non-WBC fallback path.
 1667  };
 1668  
 1669  /**
 1670   * @brief Request payload for starting or stopping the visual side-foot kick.
 1671   * @note Runtime behavior is determined by the factory gait capability and the
 1672   * motions registered in the robot software, not by a model-name gate. Detect
 1673   * an unavailable path through kRpcStatusCodeStateTransitionFailed.
 1674   * @see @ref b1_loco_model_support_matrix
 1675   */
 1676  class VisualKickParameter {
 1677  public:
 1678      /** @brief Constructs an empty payload; members are not initialized. */
 1679      VisualKickParameter() = default;
 1680  
 1681      /**
 1682       * @brief Constructs a visual-kick request.
 1683       * @param start `true` to start the action; `false` to stop it.
 1684       * @param version Visual-kick behavior implementation.
 1685       */
 1686      VisualKickParameter(bool start, VisualKickVersion version = VisualKickVersion::kV1) :
 1687          start_(start), version_(version) {
 1688      }
 1689  
 1690  public:
 1691      /** @brief Populates this request from JSON fields `start` and `version`. @param json Source JSON object. */
 1692      void FromJson(nlohmann::json &json) {
 1693          start_ = json["start"];
 1694          version_ = static_cast<VisualKickVersion>(json["version"]);
 1695      }
 1696  
 1697      /** @brief Serializes the action state and version. @return Visual-kick request JSON object. */
 1698      nlohmann::json ToJson() const {
 1699          nlohmann::json json;
 1700          json["start"] = start_;
 1701          json["version"] = static_cast<int>(version_);
 1702          return json;
 1703      }
 1704  
 1705  private:
 1706      bool start_;                ///< Whether the visual-kick action should run.
 1707      VisualKickVersion version_; ///< Visual-kick behavior implementation.
 1708  };
 1709  
 1710  /**
 1711   * @brief Request payload for entering or leaving the lion-dance preparation pose.
 1712   *
 1713   * The preparation pose is entered from walking mode and is the safe transition
 1714   * point for LionDanceMoveParameter and LionDanceStartParameter operations.
 1715   *
 1716   * @note Supported model: K1
 1717   */
 1718  class LionDancePrepareParameter {
 1719  public:
 1720      /** @brief Constructs an empty payload; start_ is not initialized. */
 1721      LionDancePrepareParameter() = default;
 1722  
 1723      /** @brief Constructs a preparation request. @param start `true` to enter; `false` to leave the pose. */
 1724      LionDancePrepareParameter(bool start) :
 1725          start_(start) {
 1726      }
 1727  
 1728      /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */
 1729      void FromJson(nlohmann::json &json) {
 1730          start_ = json["start"];
 1731      }
 1732      /** @brief Serializes the requested state. @return JSON object containing `start`. */
 1733      nlohmann::json ToJson() const {
 1734          nlohmann::json json;
 1735          json["start"] = start_;
 1736          return json;
 1737      }
 1738  
 1739  private:
 1740      bool start_; ///< Whether the robot should enter the preparation pose.
 1741  };
 1742  
 1743  /**
 1744   * @brief Request payload for starting or stopping lion-dance locomotion.
 1745   *
 1746   * Enter this behavior only from the lion-dance preparation pose or walking
 1747   * gait. It may transition to a lion-dance routine.
 1748   *
 1749   * @note Supported model: K1
 1750   */
 1751  class LionDanceMoveParameter {
 1752  public:
 1753      /** @brief Constructs an empty payload; start_ is not initialized. */
 1754      LionDanceMoveParameter() = default;
 1755  
 1756      /** @brief Constructs a locomotion request. @param start `true` to start; `false` to stop. */
 1757      LionDanceMoveParameter(bool start) :
 1758          start_(start) {
 1759      }
 1760      /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */
 1761      void FromJson(nlohmann::json &json) {
 1762          start_ = json["start"];
 1763      }
 1764      /** @brief Serializes the requested state. @return JSON object containing `start`. */
 1765      nlohmann::json ToJson() const {
 1766          nlohmann::json json;
 1767          json["start"] = start_;
 1768          return json;
 1769      }
 1770  
 1771  private:
 1772      bool start_; ///< Whether lion-dance locomotion should be active.
 1773  };
 1774  
 1775  /**
 1776   * @brief Request payload for starting a specific lion-dance routine.
 1777   *
 1778   * @warning Start a routine only from the lion-dance preparation or movement
 1779   * state. Entering from another state can create discontinuous arm commands and
 1780   * presents a safety and hardware-damage risk.
 1781   * @note Supported model: K1
 1782   */
 1783  class LionDanceStartParameter {
 1784  public:
 1785      /** @brief Constructs an empty payload; dance_idx_ is not initialized. */
 1786      LionDanceStartParameter() = default;
 1787  
 1788      /** @brief Constructs a lion-dance request. @param dance_idx Service-defined lion-dance routine index. */
 1789      LionDanceStartParameter(int dance_idx) :
 1790          dance_idx_(dance_idx) {
 1791      }
 1792  
 1793      /** @brief Populates this request from JSON field `dance_idx`. @param json Source JSON object. */
 1794      void FromJson(nlohmann::json &json) {
 1795          dance_idx_ = json["dance_idx"];
 1796      }
 1797      /** @brief Serializes the routine index. @return JSON object containing `dance_idx`. */
 1798      nlohmann::json ToJson() const {
 1799          nlohmann::json json;
 1800          json["dance_idx"] = dance_idx_;
 1801          return json;
 1802      }
 1803  
 1804  private:
 1805      int dance_idx_; ///< Service-defined lion-dance routine index.
 1806  };
 1807  
 1808  }
 1809  }
 1810  } // namespace booster::robot::b1
 1811  
 1812  #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/common/device_info.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/device_info.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/common/entities.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/entities.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | namespace b1 { | Statement / continuation | Contributes namespace b1 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * @file b1_loco_api.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * @brief Data types and RPC identifiers for the B1 locomotion service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * This header defines the wire-level request and response objects used by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * B1LocoClient. Parameter objects can be serialized with ToJson() and response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * objects can be populated with FromJson(). Unless stated otherwise, angles are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * expressed in radians, distances in metres, and durations in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | * @note The JSON conversion functions use nlohmann::json and may throw a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * nlohmann::json::exception when a required field is missing or has an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * incompatible type. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | * @anchor b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * @par Model support and runtime capability detection | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * Unless an operation or option is listed below, supported model: K1 \| T1 \| T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * Some capabilities are selected by the factory software | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * configuration and cannot be queried as individual switches through this SDK. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * Applications should use the RPC result: kRpcStatusCodeServerRefused means | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * that the capability is disabled for the installed configuration, while | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * kRpcStatusCodeStateTransitionFailed means that the requested motion is not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * available from the robot's current state or software graph. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | * Hardware-dependent hand operations additionally require the corresponding | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * device to be reported by B1LocoClient::GetHands(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | * @note The current T1_7DofArm factory configuration disables the shared action | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * capability used by WaveHand, Handshake, GetUp, GetUpWithMode, LieDown, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | * PushUp, and Dance. These calls return kRpcStatusCodeServerRefused, which is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | * the application-visible way to detect this configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | * This table is the authoritative model-capability summary for the B1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * locomotion API. Per-type and per-method documentation links here and retains | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | * only operation-specific usage or safety information. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | * \| Operation or option \| Supported models \| Restrictions \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | * \| --- \| --- \| --- \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | * \| RobotMode::kSoccer \| K1, T1 \| Soccer mode is disabled on T2. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * \| LocoApiId::kWaveHand \| K1, T1, T2 \| T2 supports start only; a manual stop request is refused. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | * \| LocoApiId::kLieDown \| K1, T1, T2 \| Availability follows the factory action configuration; disabled configurations return kRpcStatusCodeServerRefused. T1 has a lie-down trajectory and T2 has a model-specific trajectory. K1 currently accepts the request, but all of its configured nested-trajectory slots are placeholders; it can return success while commanding a non-lie-down zero-position trajectory. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | * \| GetUpVersion::kV1 \| K1, T1, T2 \| Applies to both get-up operations. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | * \| GetUpVersion::kV2 \| K1 \| Requests using this value are refused on T1 and T2. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | * \| LocoApiId::kHandshake \| K1, T1, T2 \| No model-name gate. A disabled factory action capability returns kRpcStatusCodeServerRefused; an unavailable action transition returns kRpcStatusCodeStateTransitionFailed. The current T1_7DofArm configuration is refused. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * \| Biped hand-planner operations \| Configuration-dependent \| The current K1 and T1 factory software provides these operations; handlers do not reject other models by name. A missing or unreachable planner action returns kRpcStatusCodeStateTransitionFailed. Dance returns kRpcStatusCodeServerRefused first when the shared action capability is disabled. Stopping an inactive planner returns kRpcStatusCodeBadRequest. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * \| LocoApiId::kPushUp \| Configuration-dependent \| No public B1LocoClient convenience method. Generic RPC dispatches a model-configured nested trajectory. A disabled action capability returns kRpcStatusCodeServerRefused; an unavailable trajectory can fail or execute a configured placeholder. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | * \| LocoApiId::kShoot \| Configuration-dependent \| No model-name gate. A model without the required reachable motion returns kRpcStatusCodeStateTransitionFailed. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * \| WholeBodyDanceId values 0 through 9 \| K1 \| T1 supports no whole-body dance IDs. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * \| WholeBodyDanceId::kBowAndArrow, WholeBodyDanceId::kCharlestonDance \| T2 \| T1 supports no whole-body dance IDs. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | * \| Custom trained-trajectory load/activate/unload \| K1, T2 \| T1 has no trained-trajectory body controller. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * \| EnterWBCGait / ExitWBCGait \| Configuration-dependent \| No model-name gate. If the configured gait motion is absent or cannot be entered, the call returns kRpcStatusCodeStateTransitionFailed. Current K1 factory software provides the WBC gait path. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | * \| Lion-dance operations \| Configuration-dependent \| The current K1 factory software provides the required motions; handlers do not reject other models by name. A missing or unreachable required motion normally returns kRpcStatusCodeStateTransitionFailed. A failed arm-fix precondition can instead return kRpcStatusCodeInternalServerError. LionDancePrepare can acknowledge an asynchronous intermediate transition before the final pose is entered. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | * \| GaitType values \| Configuration-dependent \| Each value maps to a body control. Current graphs make kHalfBodyHumanlikeGaitV2 broadly available and the other values primarily K1 capabilities; missing controls return kRpcStatusCodeStateTransitionFailed. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * \| VisualKickVersion values \| Configuration-dependent \| No model-name gate. kV1 requests the base visual-kick path. Where the factory software does not enable the WBC gait path, kV2 falls back to the configured non-WBC path instead of being rejected solely by version. Missing or unreachable motions return kRpcStatusCodeStateTransitionFailed. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | * \| LocoApiId::kHandOnChestGreeting \| T2 \| Requests are rejected on K1 and T1. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | * \| LocoApiId::kSwitchHandEndEffectorControlMode \| Backend-dependent \| The robot-state-manager RPC handler does not implement this ID and returns kRpcStatusCodeBadRequest. The legacy LocoApiService on the same topic does implement it. \| | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | * @see B1LocoClient | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /** @brief RPC service name used by the B1 locomotion client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | const std::string LOCO_SERVICE_NAME = "loco"; | Statement / continuation | Contributes const std::string LOCO_SERVICE_NAME = "loco"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | /** @brief Version of the B1 locomotion RPC API described by this header. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | const std::string LOCO_API_VERSION = "1.0.0.1"; | Statement / continuation | Contributes const std::string LOCO_API_VERSION = "1.0.0.1"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | * @brief Numeric identifiers for B1 locomotion RPC operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | * Applications normally call the corresponding convenience method on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * B1LocoClient. These identifiers are exposed for users of the generic | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * SendApiRequest APIs and for protocol diagnostics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | enum class LocoApiId { | Statement / continuation | Contributes enum class LocoApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | kChangeMode = 2000,                       ///&lt; Change mode; soccer mode supported model: K1 \| T1. | Configuration field | Sets kChangeMode to 2000, ///&lt; Change mode; soccer mode supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | kMove = 2001,                             ///&lt; Command planar linear and angular velocity. | Configuration field | Sets kMove to 2001, ///&lt; Command planar linear and angular velocity.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | kRotateHead = 2004,                       ///&lt; Rotate the head to a target pitch and yaw. | Configuration field | Sets kRotateHead to 2004, ///&lt; Rotate the head to a target pitch and yaw.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | kWaveHand = 2005,                         ///&lt; Wave a hand; supported model: K1 \| T1 \| T2. T2 supports start only. | Configuration field | Sets kWaveHand to 2005, ///&lt; Wave a hand; supported model: K1 \| T1 \| T2. T2 supports start only.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | kRotateHeadWithDirection = 2006,          ///&lt; Rotate the head continuously by direction. | Configuration field | Sets kRotateHeadWithDirection to 2006, ///&lt; Rotate the head continuously by direction.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | kLieDown = 2007,                          ///&lt; Dispatch model-configured lie-down slot; see the K1 safety warning above. | Configuration field | Sets kLieDown to 2007, ///&lt; Dispatch model-configured lie-down slot; see the K1 safety warning above.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | kGetUp = 2008,                            ///&lt; Get up; supported model: K1 \| T1 \| T2. Version kV2 supported model: K1. | Configuration field | Sets kGetUp to 2008, ///&lt; Get up; supported model: K1 \| T1 \| T2. Version kV2 supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | kMoveHandEndEffector = 2009,              ///&lt; Move one hand end effector; supported model: K1 \| T1. | Configuration field | Sets kMoveHandEndEffector to 2009, ///&lt; Move one hand end effector; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | kControlGripper = 2010,                   ///&lt; Control a gripper attached to either hand. | Configuration field | Sets kControlGripper to 2010, ///&lt; Control a gripper attached to either hand.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | kGetFrameTransform = 2011,                ///&lt; Query a transform between robot frames. | Configuration field | Sets kGetFrameTransform to 2011, ///&lt; Query a transform between robot frames.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | kSwitchHandEndEffectorControlMode = 2012, ///&lt; Legacy-service operation; not handled by robot-state-manager RPC. | Configuration field | Sets kSwitchHandEndEffectorControlMode to 2012, ///&lt; Legacy-service operation; not handled by robot-state-manager RPC.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | kControlDexterousHand = 2013,             ///&lt; Control individual dexterous-hand fingers. | Configuration field | Sets kControlDexterousHand to 2013, ///&lt; Control individual dexterous-hand fingers.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | kHandshake = 2015,                        ///&lt; Start or stop a factory-enabled handshake action. | Configuration field | Sets kHandshake to 2015, ///&lt; Start or stop a factory-enabled handshake action.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | kDance = 2016,                            ///&lt; Run an upper-body dance or gesture; supported model: K1 \| T1. | Configuration field | Sets kDance to 2016, ///&lt; Run an upper-body dance or gesture; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | kGetMode = 2017,                          ///&lt; Query the current robot mode. | Configuration field | Sets kGetMode to 2017, ///&lt; Query the current robot mode.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | kGetStatus = 2018,                        ///&lt; Query mode, body-control, and action status. | Configuration field | Sets kGetStatus to 2018, ///&lt; Query mode, body-control, and action status.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | kPushUp = 2019,                           ///&lt; Generic-RPC-only nested trajectory; B1LocoClient has no PushUp() wrapper. | Configuration field | Sets kPushUp to 2019, ///&lt; Generic-RPC-only nested trajectory; B1LocoClient has no PushUp() wrapper.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | kPlaySound = 2020,                        ///&lt; Play an audio file on the robot. | Configuration field | Sets kPlaySound to 2020, ///&lt; Play an audio file on the robot.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | kStopSound = 2021,                        ///&lt; Stop the currently playing audio. | Configuration field | Sets kStopSound to 2021, ///&lt; Stop the currently playing audio.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | kGetRobotInfo = 2022,                     ///&lt; Query robot identity and firmware information. | Configuration field | Sets kGetRobotInfo to 2022, ///&lt; Query robot identity and firmware information.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | kStopHandEndEffector = 2023,              ///&lt; Stop hand end-effector motion; supported model: K1 \| T1. | Configuration field | Sets kStopHandEndEffector to 2023, ///&lt; Stop hand end-effector motion; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | kShoot = 2024,                            ///&lt; Request the configured shooting motion; unavailable transitions fail. | Configuration field | Sets kShoot to 2024, ///&lt; Request the configured shooting motion; unavailable transitions fail.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | kGetUpWithMode = 2025,                    ///&lt; Get up into a mode; see GetUpVersion support. | Configuration field | Sets kGetUpWithMode to 2025, ///&lt; Get up into a mode; see GetUpVersion support.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | kZeroTorqueDrag = 2026,                   ///&lt; Enable or disable zero-torque drag; supported model: K1 \| T1. | Configuration field | Sets kZeroTorqueDrag to 2026, ///&lt; Enable or disable zero-torque drag; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | kRecordTrajectory = 2027,                 ///&lt; Start or stop trajectory recording; supported model: K1 \| T1. | Configuration field | Sets kRecordTrajectory to 2027, ///&lt; Start or stop trajectory recording; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | kReplayTrajectory = 2028,                 ///&lt; Replay a recorded trajectory; supported model: K1 \| T1. | Configuration field | Sets kReplayTrajectory to 2028, ///&lt; Replay a recorded trajectory; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | kWholeBodyDance = 2029,                   ///&lt; Run a model-specific whole-body trajectory. | Configuration field | Sets kWholeBodyDance to 2029, ///&lt; Run a model-specific whole-body trajectory.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | kUpperBodyCustomControl = 2030,           ///&lt; Start or stop upper-body custom control. | Configuration field | Sets kUpperBodyCustomControl to 2030, ///&lt; Start or stop upper-body custom control.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | kResetOdometry = 2031,                    ///&lt; Reset the robot odometry origin. | Configuration field | Sets kResetOdometry to 2031, ///&lt; Reset the robot odometry origin.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | kLoadCustomTrainedTraj = 2032,            ///&lt; Load a custom trained trajectory; supported model: K1 \| T2. | Configuration field | Sets kLoadCustomTrainedTraj to 2032, ///&lt; Load a custom trained trajectory; supported model: K1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | kActivateCustomTrainedTraj = 2033,        ///&lt; Activate a trained trajectory; supported model: K1 \| T2. | Configuration field | Sets kActivateCustomTrainedTraj to 2033, ///&lt; Activate a trained trajectory; supported model: K1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | kUnloadCustomTrainedTraj = 2034,          ///&lt; Unload a trained trajectory; supported model: K1 \| T2. | Configuration field | Sets kUnloadCustomTrainedTraj to 2034, ///&lt; Unload a trained trajectory; supported model: K1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | kEnterWBCGait = 2035,                     ///&lt; Enter the configured WBC gait; unavailable transitions fail. | Configuration field | Sets kEnterWBCGait to 2035, ///&lt; Enter the configured WBC gait; unavailable transitions fail.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | kExitWBCGait = 2036,                      ///&lt; Exit to the configured humanlike gait; unavailable transitions fail. | Configuration field | Sets kExitWBCGait to 2036, ///&lt; Exit to the configured humanlike gait; unavailable transitions fail.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | kMoveDualHandEndEffector = 2037,          ///&lt; Move both hand end effectors; supported model: K1 \| T1. | Configuration field | Sets kMoveDualHandEndEffector to 2037, ///&lt; Move both hand end effectors; supported model: K1 \| T1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | kVisualKick = 2038,                       ///&lt; Run visual kick using configured primary or fallback controls. | Configuration field | Sets kVisualKick to 2038, ///&lt; Run visual kick using configured primary or fallback controls.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | kLionDancePrepare = 2039,                 ///&lt; Enter or leave lion-dance preparation; supported model: K1. | Configuration field | Sets kLionDancePrepare to 2039, ///&lt; Enter or leave lion-dance preparation; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | kLionDanceStart = 2040,                   ///&lt; Start a lion-dance routine; supported model: K1. | Configuration field | Sets kLionDanceStart to 2040, ///&lt; Start a lion-dance routine; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | kLionDanceMove = 2041,                    ///&lt; Start or stop lion-dance locomotion; supported model: K1. | Configuration field | Sets kLionDanceMove to 2041, ///&lt; Start or stop lion-dance locomotion; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | kSwitchGait = 2042,                       ///&lt; Select a mapped body control; missing controls fail state transition. | Configuration field | Sets kSwitchGait to 2042, ///&lt; Select a mapped body control; missing controls fail state transition.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | kRotateHeadWithTime = 2043,               ///&lt; Rotate the head over a requested duration. | Configuration field | Sets kRotateHeadWithTime to 2043, ///&lt; Rotate the head over a requested duration.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | kGetSensors = 2044,                       ///&lt; Query the configured IMU sensor catalog. | Configuration field | Sets kGetSensors to 2044, ///&lt; Query the configured IMU sensor catalog.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | kGetHands = 2045,                         ///&lt; Query the configured hand catalog. | Configuration field | Sets kGetHands to 2045, ///&lt; Query the configured hand catalog.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | kGetRobotModel = 2046,                    ///&lt; Query the static robot model. | Configuration field | Sets kGetRobotModel to 2046, ///&lt; Query the static robot model.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | kGetTrainedTrajStatus = 2047,             ///&lt; Query trained-trajectory execution status. | Configuration field | Sets kGetTrainedTrajStatus to 2047, ///&lt; Query trained-trajectory execution status.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | kHandOnChestGreeting = 2050,              ///&lt; Raise or lower the chest greeting; supported model: T2. | Configuration field | Sets kHandOnChestGreeting to 2050, ///&lt; Raise or lower the chest greeting; supported model: T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | * @brief Available humanlike gait implementations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * @note The RPC handler does not gate these values by model. Each value maps to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * a body control in the active state graph. Current configurations broadly | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * provide kHalfBodyHumanlikeGaitV2, while the other values are primarily K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * capabilities. If the mapped control cannot be selected, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | enum class GaitType { | Statement / continuation | Contributes enum class GaitType { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | kWholeBodyHumanlikeGait = 0,   ///&lt; Whole-body gait currently configured primarily on K1. | Configuration field | Sets kWholeBodyHumanlikeGait to 0, ///&lt; Whole-body gait currently configured primarily on K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | kHalfBodyHumanlikeGait = 1,    ///&lt; Legacy half-body gait currently configured primarily on K1. | Configuration field | Sets kHalfBodyHumanlikeGait to 1, ///&lt; Legacy half-body gait currently configured primarily on K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | kHalfBodyHumanlikeGaitV2 = 2,  ///&lt; Updated half-body gait broadly available in current configurations. | Configuration field | Sets kHalfBodyHumanlikeGaitV2 to 2, ///&lt; Updated half-body gait broadly available in current configurations.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | kWholeBodyHumanlikeGaitV2 = 3, ///&lt; Updated whole-body gait currently configured primarily on K1. | Configuration field | Sets kWholeBodyHumanlikeGaitV2 to 3, ///&lt; Updated whole-body gait currently configured primarily on K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | * @brief Request payload for rotating the head to a target orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | * The target is expressed as pitch and yaw angles relative to the robot's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | * neutral head orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | class RotateHeadParameter { | Statement / continuation | Contributes class RotateHeadParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | /** @brief Constructs an empty payload; members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | RotateHeadParameter() = default; | Statement / continuation | Contributes RotateHeadParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | * @brief Constructs a head-rotation request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | * @param pitch Target pitch angle in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | * @param yaw Target yaw angle in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | RotateHeadParameter(float pitch, float yaw) : | Statement / continuation | Contributes RotateHeadParameter(float pitch, float yaw) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | pitch_(pitch), | Statement / continuation | Contributes pitch_(pitch), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | yaw_(yaw) { | Statement / continuation | Contributes yaw_(yaw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | * @brief Populates this request from a JSON object. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | * @param json JSON object containing numeric `pitch` and `yaw` fields. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | pitch_ = json["pitch"]; | Configuration field | Sets pitch_ to json["pitch"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | yaw_ = json["yaw"]; | Configuration field | Sets yaw_ to json["yaw"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * @brief Serializes this request to its RPC JSON representation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | * @return JSON object containing `pitch` and `yaw`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | json["pitch"] = pitch_; | Statement / continuation | Contributes json["pitch"] = pitch_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | json["yaw"] = yaw_; | Statement / continuation | Contributes json["yaw"] = yaw_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | float pitch_; ///&lt; Target pitch angle in radians. | Statement / continuation | Contributes float pitch_; ///&lt; Target pitch angle in radians. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | float yaw_;   ///&lt; Target yaw angle in radians. | Statement / continuation | Contributes float yaw_; ///&lt; Target yaw angle in radians. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | /** @brief Request payload for timed head rotation. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | class RotateHeadWithTimeParameter { | Statement / continuation | Contributes class RotateHeadWithTimeParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | /** @brief Constructs an empty payload; members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | RotateHeadWithTimeParameter() = default; | Statement / continuation | Contributes RotateHeadWithTimeParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | * @brief Constructs a timed head-rotation request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 205 | * @param pitch Target pitch angle in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 | * @param yaw Target yaw angle in radians. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | * @param time_millis Time allowed to reach the target, in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | RotateHeadWithTimeParameter(float pitch, float yaw, int time_millis) : | Statement / continuation | Contributes RotateHeadWithTimeParameter(float pitch, float yaw, int time_millis) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | pitch_(pitch), | Statement / continuation | Contributes pitch_(pitch), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | yaw_(yaw), | Statement / continuation | Contributes yaw_(yaw), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | time_millis_(time_millis) { | Statement / continuation | Contributes time_millis_(time_millis) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 217 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 218 | * @param json JSON object containing `pitch`, `yaw`, and `time_millis`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | pitch_ = json["pitch"]; | Configuration field | Sets pitch_ to json["pitch"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | yaw_ = json["yaw"]; | Configuration field | Sets yaw_ to json["yaw"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | time_millis_ = json["time_millis"]; | Configuration field | Sets time_millis_ to json["time_millis"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | * @brief Serializes this request to JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 | * @return JSON object containing the target angles and duration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 230 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | json["pitch"] = pitch_; | Statement / continuation | Contributes json["pitch"] = pitch_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | json["yaw"] = yaw_; | Statement / continuation | Contributes json["yaw"] = yaw_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | json["time_millis"] = time_millis_; | Statement / continuation | Contributes json["time_millis"] = time_millis_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | float pitch_;    ///&lt; Target pitch angle in radians. | Statement / continuation | Contributes float pitch_; ///&lt; Target pitch angle in radians. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | float yaw_;      ///&lt; Target yaw angle in radians. | Statement / continuation | Contributes float yaw_; ///&lt; Target yaw angle in radians. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | int time_millis_; ///&lt; Requested motion duration in milliseconds. | Statement / continuation | Contributes int time_millis_; ///&lt; Requested motion duration in milliseconds. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 246 | * @brief Request payload for changing the robot operating mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | * @note RobotMode::kSoccer supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | class ChangeModeParameter { | Statement / continuation | Contributes class ChangeModeParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | /** @brief Constructs an empty payload; mode_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | ChangeModeParameter() = default; | Statement / continuation | Contributes ChangeModeParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | /** @brief Constructs a mode-change request. @param mode Target robot mode. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | ChangeModeParameter(booster::robot::RobotMode mode) : | Statement / continuation | Contributes ChangeModeParameter(booster::robot::RobotMode mode) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | mode_(mode) { | Statement / continuation | Contributes mode_(mode) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | /** @brief Populates this request from a JSON `mode` value. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | mode_ = static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]); | Configuration field | Sets mode_ to static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | /** @brief Serializes the target mode. @return JSON object containing integer field `mode`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 267 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | json["mode"] = static_cast&lt;int&gt;(mode_); | Statement / continuation | Contributes json["mode"] = static_cast&lt;int&gt;(mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | booster::robot::RobotMode mode_; ///&lt; Target robot operating mode. | Configuration field | Sets booster to :robot::RobotMode mode_; ///&lt; Target robot operating mode.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | * @brief Request payload for selecting a humanlike gait implementation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | * @note Availability is determined by the selected GaitType value and the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 280 | * active robot software configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 281 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 | class SwitchGaitParameter { | Statement / continuation | Contributes class SwitchGaitParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | /** @brief Constructs a request for the default whole-body gait. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 285 | SwitchGaitParameter() = default; | Statement / continuation | Contributes SwitchGaitParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | /** @brief Constructs a gait-switch request. @param gait_type Target gait implementation. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 | SwitchGaitParameter(GaitType gait_type) : | Statement / continuation | Contributes SwitchGaitParameter(GaitType gait_type) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | gait_type_(gait_type) { | Statement / continuation | Contributes gait_type_(gait_type) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | /** @brief Populates this request from JSON field `gait_type`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | gait_type_ = static_cast&lt;GaitType&gt;(json["gait_type"]); | Configuration field | Sets gait_type_ to static_cast&lt;GaitType&gt;(json["gait_type"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | /** @brief Serializes the gait selection. @return JSON object containing `gait_type`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 299 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | json["gait_type"] = static_cast&lt;int&gt;(gait_type_); | Statement / continuation | Contributes json["gait_type"] = static_cast&lt;int&gt;(gait_type_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | GaitType gait_type_ = GaitType::kWholeBodyHumanlikeGait; ///&lt; Target gait implementation. | Statement / continuation | Contributes GaitType gait_type_ = GaitType::kWholeBodyHumanlikeGait; ///&lt; Target gait implementation. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | /** @brief Response payload returned by the get-mode operation. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | class GetModeResponse { | Statement / continuation | Contributes class GetModeResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | /** @brief Constructs an empty response; mode_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 | GetModeResponse() = default; | Statement / continuation | Contributes GetModeResponse() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | /** @brief Parses the response JSON field `mode`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 317 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | mode_ = static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]); | Configuration field | Sets mode_ to static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | /** @brief Serializes this response. @return JSON object containing integer field `mode`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | json["mode"] = static_cast&lt;int&gt;(mode_); | Statement / continuation | Contributes json["mode"] = static_cast&lt;int&gt;(mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | booster::robot::RobotMode mode_; ///&lt; Current robot operating mode. | Configuration field | Sets booster to :robot::RobotMode mode_; ///&lt; Current robot operating mode.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 | * @brief Response payload describing the robot's current locomotion status. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 334 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | * The response reports the active operating mode, body controller, and any | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | * currently executing high-level actions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 338 | class GetStatusResponse { | Statement / continuation | Contributes class GetStatusResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | /** @brief Constructs an empty response; scalar members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | GetStatusResponse() = default; | Statement / continuation | Contributes GetStatusResponse() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 344 | * @brief Populates this response from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 345 | * @param json JSON object containing `current_mode`, `current_body_control`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 346 | * and an array named `current_actions`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 347 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 348 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | current_mode_ = static_cast&lt;booster::robot::RobotMode&gt;(json["current_mode"]); | Configuration field | Sets current_mode_ to static_cast&lt;booster::robot::RobotMode&gt;(json["current_mode"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | current_body_control_ = static_cast&lt;booster::robot::BodyControl&gt;(json["current_body_control"]); | Configuration field | Sets current_body_control_ to static_cast&lt;booster::robot::BodyControl&gt;(json["current_body_control"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | std::vector&lt;booster::robot::Action&gt; actions_vec; | Configuration field | Sets std to :vector&lt;booster::robot::Action&gt; actions_vec;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | for (const auto &item : json["current_actions"]) { | Statement / continuation | Contributes for (const auto &item : json["current_actions"]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | actions_vec.push_back(static_cast&lt;booster::robot::Action&gt;(item)); | Statement / continuation | Contributes actions_vec.push_back(static_cast&lt;booster::robot::Action&gt;(item)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 | current_actions_ = std::move(actions_vec); | Configuration field | Sets current_actions_ to std::move(actions_vec);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 359 | * @brief Serializes this status response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 360 | * @return JSON object containing mode, body-control, and action values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 361 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 362 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | json["current_mode"] = static_cast&lt;int&gt;(current_mode_); | Statement / continuation | Contributes json["current_mode"] = static_cast&lt;int&gt;(current_mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | json["current_body_control"] = static_cast&lt;int&gt;(current_body_control_); | Statement / continuation | Contributes json["current_body_control"] = static_cast&lt;int&gt;(current_body_control_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | std::vector&lt;int&gt; actions_int_vec; | Configuration field | Sets std to :vector&lt;int&gt; actions_int_vec;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | for (const auto &action : current_actions_) { | Statement / continuation | Contributes for (const auto &action : current_actions_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | actions_int_vec.push_back(static_cast&lt;int&gt;(action)); | Statement / continuation | Contributes actions_int_vec.push_back(static_cast&lt;int&gt;(action)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | json["current_actions"] = actions_int_vec; | Statement / continuation | Contributes json["current_actions"] = actions_int_vec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | booster::robot::RobotMode current_mode_; ///&lt; Current robot operating mode. | Configuration field | Sets booster to :robot::RobotMode current_mode_; ///&lt; Current robot operating mode.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | booster::robot::BodyControl current_body_control_; ///&lt; Active body-control implementation. | Configuration field | Sets booster to :robot::BodyControl current_body_control_; ///&lt; Active body-control implementation.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | std::vector&lt;booster::robot::Action&gt; current_actions_; ///&lt; High-level actions currently running. | Configuration field | Sets std to :vector&lt;booster::robot::Action&gt; current_actions_; ///&lt; High-level actions currently running.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | /** @brief Response payload containing robot identity and firmware metadata. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 381 | class GetRobotInfoResponse { | Statement / continuation | Contributes class GetRobotInfoResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | /** @brief Constructs an empty robot-information response. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 384 | GetRobotInfoResponse() = default; | Statement / continuation | Contributes GetRobotInfoResponse() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 387 | * @brief Populates all robot-information fields from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 388 | * @param json JSON object containing `name`, `nickname`, `version`, `model`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 389 | * `serial_number`, `edition`, and `region`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 390 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 391 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | name_ = json["name"]; | Configuration field | Sets name_ to json["name"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | nickname_ = json["nickname"]; | Configuration field | Sets nickname_ to json["nickname"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | version_ = json["version"]; | Configuration field | Sets version_ to json["version"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | model_ = json["model"]; | Configuration field | Sets model_ to json["model"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | serial_number_ = json["serial_number"]; | Configuration field | Sets serial_number_ to json["serial_number"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | edition_ = json["edition"]; | Configuration field | Sets edition_ to json["edition"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | region_ = json["region"]; | Configuration field | Sets region_ to json["region"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | /** @brief Serializes all robot-information fields. @return Robot-information JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 402 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | json["name"] = name_; | Statement / continuation | Contributes json["name"] = name_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | json["nickname"] = nickname_; | Statement / continuation | Contributes json["nickname"] = nickname_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | json["version"] = version_; | Statement / continuation | Contributes json["version"] = version_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | json["model"] = model_; | Statement / continuation | Contributes json["model"] = model_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | json["serial_number"] = serial_number_; | Statement / continuation | Contributes json["serial_number"] = serial_number_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | json["edition"] = edition_; | Statement / continuation | Contributes json["edition"] = edition_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | json["region"] = region_; | Statement / continuation | Contributes json["region"] = region_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | std::string name_;          ///&lt; Official robot name. | Configuration field | Sets std to :string name_; ///&lt; Official robot name.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | std::string nickname_;      ///&lt; User-defined nickname configured in the Booster mobile app. | Configuration field | Sets std to :string nickname_; ///&lt; User-defined nickname configured in the Booster mobile app.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | std::string version_;       ///&lt; Robot firmware version. | Configuration field | Sets std to :string version_; ///&lt; Robot firmware version.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | std::string model_;         ///&lt; Robot model name. | Configuration field | Sets std to :string model_; ///&lt; Robot model name.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | std::string serial_number_; ///&lt; Robot serial number. | Configuration field | Sets std to :string serial_number_; ///&lt; Robot serial number.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | std::string edition_;       ///&lt; Product edition, for example `K1 ...` or `T1 ...`. | Configuration field | Sets std to :string edition_; ///&lt; Product edition, for example `K1 ...` or `T1 ...`.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | std::string region_;        ///&lt; Product region, for example `CN` or `Global`. | Configuration field | Sets std to :string region_; ///&lt; Product region, for example `CN` or `Global`.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | /** @brief Request payload for planar robot velocity control. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 425 | class MoveParameter { | Statement / continuation | Contributes class MoveParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | /** @brief Constructs an empty payload; velocity members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 428 | MoveParameter() = default; | Statement / continuation | Contributes MoveParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | * @brief Constructs a planar velocity request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 432 | * @param vx Forward linear velocity in metres per second. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 433 | * @param vy Lateral linear velocity in metres per second. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | * @param vyaw Yaw angular velocity in radians per second. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 435 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 436 | MoveParameter(float vx, float vy, float vyaw) : | Statement / continuation | Contributes MoveParameter(float vx, float vy, float vyaw) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | vx_(vx), | Statement / continuation | Contributes vx_(vx), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | vy_(vy), | Statement / continuation | Contributes vy_(vy), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | vyaw_(vyaw) { | Statement / continuation | Contributes vyaw_(vyaw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 444 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 445 | * @param json JSON object containing numeric `vx`, `vy`, and `vyaw` fields. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 446 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 447 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | vx_ = json["vx"]; | Configuration field | Sets vx_ to json["vx"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | vy_ = json["vy"]; | Configuration field | Sets vy_ to json["vy"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | vyaw_ = json["vyaw"]; | Configuration field | Sets vyaw_ to json["vyaw"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | /** @brief Serializes the velocity command. @return JSON object containing `vx`, `vy`, and `vyaw`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 454 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | json["vx"] = vx_; | Statement / continuation | Contributes json["vx"] = vx_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | json["vy"] = vy_; | Statement / continuation | Contributes json["vy"] = vy_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | json["vyaw"] = vyaw_; | Statement / continuation | Contributes json["vyaw"] = vyaw_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 461 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 462 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | float vx_;   ///&lt; Forward linear velocity in metres per second. | Statement / continuation | Contributes float vx_; ///&lt; Forward linear velocity in metres per second. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 464 | float vy_;   ///&lt; Lateral linear velocity in metres per second. | Statement / continuation | Contributes float vy_; ///&lt; Lateral linear velocity in metres per second. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 465 | float vyaw_; ///&lt; Yaw angular velocity in radians per second. | Statement / continuation | Contributes float vyaw_; ///&lt; Yaw angular velocity in radians per second. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 466 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 469 | * @brief Request payload for continuous, direction-based head rotation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 470 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | * Each direction is conventionally one of `-1`, `0`, or `1`. A zero value | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 472 | * stops motion about that axis. See B1LocoClient::RotateHeadWithDirection() for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 473 | * the direction mapping used by the client API. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 474 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 475 | class RotateHeadWithDirectionParameter { | Statement / continuation | Contributes class RotateHeadWithDirectionParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | /** @brief Constructs an empty payload; members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 478 | RotateHeadWithDirectionParameter() = default; | Statement / continuation | Contributes RotateHeadWithDirectionParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 481 | * @brief Constructs a direction-based head request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 482 | * @param pitch_direction Pitch-axis direction (`-1`, `0`, or `1`). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 483 | * @param yaw_direction Yaw-axis direction (`-1`, `0`, or `1`). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 484 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 485 | RotateHeadWithDirectionParameter(int pitch_direction, int yaw_direction) : | Statement / continuation | Contributes RotateHeadWithDirectionParameter(int pitch_direction, int yaw_direction) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 486 | pitch_direction_(pitch_direction), | Statement / continuation | Contributes pitch_direction_(pitch_direction), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 | yaw_direction_(yaw_direction) { | Statement / continuation | Contributes yaw_direction_(yaw_direction) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 489 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 490 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | /** @brief Populates this request from JSON. @param json Source object with both direction fields. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 492 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | pitch_direction_ = json["pitch_direction"]; | Configuration field | Sets pitch_direction_ to json["pitch_direction"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | yaw_direction_ = json["yaw_direction"]; | Configuration field | Sets yaw_direction_ to json["yaw_direction"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 496 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 497 | /** @brief Serializes both direction fields. @return Direction-control JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 498 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | json["pitch_direction"] = pitch_direction_; | Statement / continuation | Contributes json["pitch_direction"] = pitch_direction_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | json["yaw_direction"] = yaw_direction_; | Statement / continuation | Contributes json["yaw_direction"] = yaw_direction_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 502 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | int pitch_direction_; ///&lt; Pitch-axis direction command (`-1`, `0`, or `1`). | Statement / continuation | Contributes int pitch_direction_; ///&lt; Pitch-axis direction command (`-1`, `0`, or `1`). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 507 | int yaw_direction_;   ///&lt; Yaw-axis direction command (`-1`, `0`, or `1`). | Statement / continuation | Contributes int yaw_direction_; ///&lt; Yaw-axis direction command (`-1`, `0`, or `1`). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 508 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 509 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 510 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 511 | * @brief Available implementations of the automatic get-up behavior. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 512 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 513 | * @note GetUpVersion::kV2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 514 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 515 | enum class GetUpVersion { | Statement / continuation | Contributes enum class GetUpVersion { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 516 | kV1 = 0, ///&lt; Initial/base get-up behavior; supported model: K1 \| T1 \| T2. | Configuration field | Sets kV1 to 0, ///&lt; Initial/base get-up behavior; supported model: K1 \| T1 \| T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | kV2 = 1, ///&lt; BMM get-up behavior; supported model: K1. | Configuration field | Sets kV2 to 1, ///&lt; BMM get-up behavior; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 519 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 520 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 521 | * @brief Request payload for automatic get-up. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 522 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 523 | * @note GetUpVersion::kV2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 524 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 525 | class GetUpParameter { | Statement / continuation | Contributes class GetUpParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 526 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | /** @brief Constructs a request using GetUpVersion::kV1. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 528 | GetUpParameter() = default; | Statement / continuation | Contributes GetUpParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 530 | /** @brief Constructs a get-up request. @param version Behavior implementation to run. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 531 | GetUpParameter(GetUpVersion version) : | Statement / continuation | Contributes GetUpParameter(GetUpVersion version) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | version_(version) { | Statement / continuation | Contributes version_(version) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 533 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 534 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 535 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 537 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 538 | * @param json Source JSON object. Missing `version` defaults to GetUpVersion::kV1. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 539 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 540 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 541 | if (json.contains("version")) { | Statement / continuation | Contributes if (json.contains("version")) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 | version_ = static_cast&lt;GetUpVersion&gt;(json["version"]); | Configuration field | Sets version_ to static_cast&lt;GetUpVersion&gt;(json["version"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | version_ = GetUpVersion::kV1; | Configuration field | Sets version_ to GetUpVersion::kV1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 546 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 547 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 548 | /** @brief Serializes the behavior version. @return JSON object containing `version`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 549 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | json["version"] = static_cast&lt;int&gt;(version_); | Statement / continuation | Contributes json["version"] = static_cast&lt;int&gt;(version_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 552 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | GetUpVersion version_ = GetUpVersion::kV1; ///&lt; Get-up behavior implementation. | Statement / continuation | Contributes GetUpVersion version_ = GetUpVersion::kV1; ///&lt; Get-up behavior implementation. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 557 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 558 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 559 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 560 | * @brief Request payload for getting up and entering a requested robot mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 561 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 562 | * @note GetUpVersion::kV2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 563 | * @note T2 supports kV1 with walking mode, but soccer mode is disabled on T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 564 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 565 | class GetUpWithModeParameter { | Statement / continuation | Contributes class GetUpWithModeParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 566 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 568 | * @brief Constructs an empty request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 569 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 570 | * The mode defaults to RobotMode::kUnknown and the behavior defaults to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 571 | * GetUpVersion::kV1. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 572 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 573 | GetUpWithModeParameter() = default; | Statement / continuation | Contributes GetUpWithModeParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 574 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 575 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 576 | * @brief Constructs a get-up request with a post-action mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 577 | * @param mode Mode to enter after getting up, normally walking or soccer. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 578 | * @param version Get-up behavior implementation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 579 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 580 | GetUpWithModeParameter(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) : | Statement / continuation | Contributes GetUpWithModeParameter(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 581 | mode_(mode), version_(version) { | Statement / continuation | Contributes mode_(mode), version_(version) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 582 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 583 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 584 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 586 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 587 | * @param json Object containing `mode`; missing `version` defaults to kV1. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 588 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 589 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 590 | mode_ = static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]); | Configuration field | Sets mode_ to static_cast&lt;booster::robot::RobotMode&gt;(json["mode"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | if (json.contains("version")) { | Statement / continuation | Contributes if (json.contains("version")) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 592 | version_ = static_cast&lt;GetUpVersion&gt;(json["version"]); | Configuration field | Sets version_ to static_cast&lt;GetUpVersion&gt;(json["version"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 594 | version_ = GetUpVersion::kV1; | Configuration field | Sets version_ to GetUpVersion::kV1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 597 | /** @brief Serializes the target mode and behavior version. @return Request JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 598 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | json["mode"] = static_cast&lt;int&gt;(mode_); | Statement / continuation | Contributes json["mode"] = static_cast&lt;int&gt;(mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 601 | json["version"] = static_cast&lt;int&gt;(version_); | Statement / continuation | Contributes json["version"] = static_cast&lt;int&gt;(version_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 602 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 603 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 604 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 605 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | booster::robot::RobotMode mode_ = booster::robot::RobotMode::kUnknown; ///&lt; Mode entered after get-up. | Configuration field | Sets booster to :robot::RobotMode mode_ = booster::robot::RobotMode::kUnknown; ///&lt; Mode entered after get-up.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | GetUpVersion version_ = GetUpVersion::kV1; ///&lt; Get-up behavior implementation. | Statement / continuation | Contributes GetUpVersion version_ = GetUpVersion::kV1; ///&lt; Get-up behavior implementation. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 608 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 609 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 610 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 611 | * @brief Request payload for starting or stopping the hand-waving action. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 612 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 613 | * @note Start and stop supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 614 | * @note T2 supports start only; a manual stop request is refused because its | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 615 | * built-in trajectory completes automatically. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 616 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 617 | class WaveHandParameter { | Statement / continuation | Contributes class WaveHandParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 618 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | /** @brief Constructs an empty payload; members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 620 | WaveHandParameter() = default; | Statement / continuation | Contributes WaveHandParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 622 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 623 | * @brief Constructs a hand-waving request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 624 | * @param hand_index Hand that performs the action. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 625 | * @param hand_action Action command, normally open to start or close to stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 626 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 627 | WaveHandParameter(HandIndex hand_index, HandAction hand_action) : | Statement / continuation | Contributes WaveHandParameter(HandIndex hand_index, HandAction hand_action) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 628 | hand_index_(hand_index), hand_action_(hand_action) { | Statement / continuation | Contributes hand_index_(hand_index), hand_action_(hand_action) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 630 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 631 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | /** @brief Populates this request from JSON. @param json Object containing `hand_index` and `hand_action`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 633 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 | hand_index_ = static_cast&lt;HandIndex&gt;(json["hand_index"]); | Configuration field | Sets hand_index_ to static_cast&lt;HandIndex&gt;(json["hand_index"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | hand_action_ = static_cast&lt;HandAction&gt;(json["hand_action"]); | Configuration field | Sets hand_action_ to static_cast&lt;HandAction&gt;(json["hand_action"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 637 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 638 | /** @brief Serializes this request. @return JSON object containing the hand and action values. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 639 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | json["hand_index"] = static_cast&lt;int&gt;(hand_index_); | Statement / continuation | Contributes json["hand_index"] = static_cast&lt;int&gt;(hand_index_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 642 | json["hand_action"] = static_cast&lt;int&gt;(hand_action_); | Statement / continuation | Contributes json["hand_action"] = static_cast&lt;int&gt;(hand_action_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 643 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 645 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 646 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | HandIndex hand_index_;   ///&lt; Hand that performs the wave. | Statement / continuation | Contributes HandIndex hand_index_; ///&lt; Hand that performs the wave. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 648 | HandAction hand_action_; ///&lt; Command that starts or stops the action. | Statement / continuation | Contributes HandAction hand_action_; ///&lt; Command that starts or stops the action. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 649 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 652 | * @brief Request payload for starting or stopping the handshake action. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 653 | * @note The robot-state-manager handler has no model-name gate. A factory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 654 | * configuration with this action capability disabled, including the current | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 655 | * T1_7DofArm configuration, returns kRpcStatusCodeServerRefused. An unavailable | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 656 | * action transition returns kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 657 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 658 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 659 | class HandshakeParameter { | Statement / continuation | Contributes class HandshakeParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 660 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | /** @brief Constructs an empty payload; hand_action_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 662 | HandshakeParameter() = default; | Statement / continuation | Contributes HandshakeParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 663 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 664 | /** @brief Constructs a handshake request. @param hand_action Command that starts or stops the action. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 665 | HandshakeParameter(HandAction hand_action) : | Statement / continuation | Contributes HandshakeParameter(HandAction hand_action) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 666 | hand_action_(hand_action) { | Statement / continuation | Contributes hand_action_(hand_action) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 667 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 669 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | /** @brief Populates this request from JSON field `hand_action`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 671 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 672 | hand_action_ = static_cast&lt;HandAction&gt;(json["hand_action"]); | Configuration field | Sets hand_action_ to static_cast&lt;HandAction&gt;(json["hand_action"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 674 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 675 | /** @brief Serializes the handshake command. @return JSON object containing `hand_action`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 676 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | json["hand_action"] = static_cast&lt;int&gt;(hand_action_); | Statement / continuation | Contributes json["hand_action"] = static_cast&lt;int&gt;(hand_action_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 679 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 680 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 682 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | HandAction hand_action_; ///&lt; Command that starts or stops the handshake action. | Statement / continuation | Contributes HandAction hand_action_; ///&lt; Command that starts or stops the handshake action. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 684 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 686 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 687 | * @brief Request payload for the hand-on-chest greeting pose. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 688 | * @note Supported model: T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 689 | * @note Lowering the hand requires the raised greeting trajectory to be active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 690 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 691 | class HandOnChestGreetingParameter { | Statement / continuation | Contributes class HandOnChestGreetingParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 692 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | /** @brief Constructs a request that leaves the hand lowered. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 694 | HandOnChestGreetingParameter() = default; | Statement / continuation | Contributes HandOnChestGreetingParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 695 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 696 | /** @brief Constructs a greeting request. @param up `true` to raise the hand; `false` to lower it. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 697 | HandOnChestGreetingParameter(bool up) : | Statement / continuation | Contributes HandOnChestGreetingParameter(bool up) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 698 | up_(up) { | Statement / continuation | Contributes up_(up) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 699 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 700 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 701 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | /** @brief Populates this request from JSON field `up`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 703 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 704 | up_ = json["up"]; | Configuration field | Sets up_ to json["up"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 705 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 706 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 707 | /** @brief Serializes the greeting command. @return JSON object containing `up`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 708 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | json["up"] = up_; | Statement / continuation | Contributes json["up"] = up_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 711 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 712 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 713 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 714 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | bool up_ = false; ///&lt; Whether the hand should be raised to the chest. | Statement / continuation | Contributes bool up_ = false; ///&lt; Whether the hand should be raised to the chest. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 716 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 717 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 718 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 719 | * @brief Request payload for moving one hand end effector. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 720 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 721 | * Target and auxiliary postures are expressed in the robot base/torso frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 722 | * The auxiliary posture, when present, defines a point on an arc trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 723 | * The `new_version` flag selects the corrected orientation semantics used by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 724 | * B1LocoClient::MoveHandEndEffectorV2(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 725 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 726 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 727 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 728 | class MoveHandEndEffectorParameter { | Statement / continuation | Contributes class MoveHandEndEffectorParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 729 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | /** @brief Constructs an empty request with a 1000 ms default duration. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 731 | MoveHandEndEffectorParameter() = default; | Statement / continuation | Contributes MoveHandEndEffectorParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 732 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 733 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 734 | * @brief Constructs a request without an auxiliary posture. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 735 | * @param target_posture Target position and orientation in the base frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 736 | * @param time_millis Requested motion duration in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 737 | * @param hand_index Hand end effector to move. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 738 | * @deprecated This constructor selects the legacy orientation behavior. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 739 | * Use the overload with `new_version` set to `true` for new integrations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 740 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 741 | MoveHandEndEffectorParameter( | Statement / continuation | Contributes MoveHandEndEffectorParameter( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 742 | const Posture &target_posture, | Statement / continuation | Contributes const Posture &target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 743 | int time_millis, | Statement / continuation | Contributes int time_millis, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 744 | HandIndex hand_index) : | Statement / continuation | Contributes HandIndex hand_index) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 745 | target_posture_(target_posture), | Statement / continuation | Contributes target_posture_(target_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 746 | time_millis_(time_millis), | Statement / continuation | Contributes time_millis_(time_millis), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 747 | hand_index_(hand_index) { | Statement / continuation | Contributes hand_index_(hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 748 | has_aux_ = false; | Configuration field | Sets has_aux_ to false;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 750 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 751 | * @brief Constructs a request with an auxiliary trajectory posture. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 752 | * @param target_posture Target position and orientation in the base frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 753 | * @param aux_posture Auxiliary posture on the end-effector motion arc. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 754 | * @param time_millis Requested motion duration in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 755 | * @param hand_index Hand end effector to move. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 756 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 757 | MoveHandEndEffectorParameter( | Statement / continuation | Contributes MoveHandEndEffectorParameter( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 758 | const Posture &target_posture, | Statement / continuation | Contributes const Posture &target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 759 | const Posture &aux_posture, | Statement / continuation | Contributes const Posture &aux_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 760 | int time_millis, | Statement / continuation | Contributes int time_millis, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 761 | HandIndex hand_index) : | Statement / continuation | Contributes HandIndex hand_index) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 762 | target_posture_(target_posture), | Statement / continuation | Contributes target_posture_(target_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 763 | aux_posture_(aux_posture), | Statement / continuation | Contributes aux_posture_(aux_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 764 | time_millis_(time_millis), | Statement / continuation | Contributes time_millis_(time_millis), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 765 | hand_index_(hand_index) { | Statement / continuation | Contributes hand_index_(hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 766 | has_aux_ = true; | Configuration field | Sets has_aux_ to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 768 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 769 | * @brief Constructs a request and explicitly selects orientation semantics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 770 | * @param target_posture Target position and orientation in the base frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 771 | * @param time_millis Requested motion duration in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 772 | * @param hand_index Hand end effector to move. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 773 | * @param new_version `true` for corrected V2 orientation semantics; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 774 | * `false` for legacy behavior. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 775 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 776 | MoveHandEndEffectorParameter( | Statement / continuation | Contributes MoveHandEndEffectorParameter( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 777 | const Posture &target_posture, | Statement / continuation | Contributes const Posture &target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 778 | int time_millis, | Statement / continuation | Contributes int time_millis, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 779 | HandIndex hand_index, | Statement / continuation | Contributes HandIndex hand_index, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 780 | bool new_version) : | Statement / continuation | Contributes bool new_version) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 781 | target_posture_(target_posture), | Statement / continuation | Contributes target_posture_(target_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 782 | time_millis_(time_millis), | Statement / continuation | Contributes time_millis_(time_millis), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 783 | hand_index_(hand_index), | Statement / continuation | Contributes hand_index_(hand_index), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 784 | new_version_(new_version) { | Statement / continuation | Contributes new_version_(new_version) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 785 | has_aux_ = false; | Configuration field | Sets has_aux_ to false;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 787 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 788 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 790 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 791 | * @param json Object containing `target_posture`, `time_millis`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 792 | * `hand_index`, `has_aux`, and `new_version`. `aux_posture` is required | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 793 | * when `has_aux` is `true`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 794 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 795 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 796 | target_posture_.FromJson(json["target_posture"]); | Statement / continuation | Contributes target_posture_.FromJson(json["target_posture"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 797 | has_aux_ = json["has_aux"]; | Configuration field | Sets has_aux_ to json["has_aux"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | if (has_aux_) { | Statement / continuation | Contributes if (has_aux_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 799 | aux_posture_.FromJson(json["aux_posture"]); | Statement / continuation | Contributes aux_posture_.FromJson(json["aux_posture"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 800 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 801 | time_millis_ = json["time_millis"]; | Configuration field | Sets time_millis_ to json["time_millis"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | hand_index_ = static_cast&lt;HandIndex&gt;(json["hand_index"]); | Configuration field | Sets hand_index_ to static_cast&lt;HandIndex&gt;(json["hand_index"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | new_version_ = json["new_version"]; | Configuration field | Sets new_version_ to json["new_version"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 805 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 806 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 807 | * @brief Serializes this end-effector motion request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 808 | * @return JSON object containing the target and optional auxiliary posture. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 809 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 810 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 812 | json["target_posture"] = target_posture_.ToJson(); | Statement / continuation | Contributes json["target_posture"] = target_posture_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 813 | if (has_aux_) { | Statement / continuation | Contributes if (has_aux_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 814 | json["aux_posture"] = aux_posture_.ToJson(); | Statement / continuation | Contributes json["aux_posture"] = aux_posture_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 815 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 816 | json["time_millis"] = time_millis_; | Statement / continuation | Contributes json["time_millis"] = time_millis_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 817 | json["hand_index"] = static_cast&lt;int&gt;(hand_index_); | Statement / continuation | Contributes json["hand_index"] = static_cast&lt;int&gt;(hand_index_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 818 | json["has_aux"] = has_aux_; | Statement / continuation | Contributes json["has_aux"] = has_aux_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 819 | json["new_version"] = new_version_; | Statement / continuation | Contributes json["new_version"] = new_version_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 820 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 821 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 822 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 823 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | Posture target_posture_;    ///&lt; Target posture in the base/torso frame. | Statement / continuation | Contributes Posture target_posture_; ///&lt; Target posture in the base/torso frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 825 | Posture aux_posture_;       ///&lt; Optional posture on the motion arc. | Statement / continuation | Contributes Posture aux_posture_; ///&lt; Optional posture on the motion arc. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 826 | int time_millis_ = 1000;    ///&lt; Requested motion duration in milliseconds. | Statement / continuation | Contributes int time_millis_ = 1000; ///&lt; Requested motion duration in milliseconds. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 827 | HandIndex hand_index_;      ///&lt; Hand end effector to move. | Statement / continuation | Contributes HandIndex hand_index_; ///&lt; Hand end effector to move. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 828 | bool has_aux_ = false;      ///&lt; Whether aux_posture_ is included in the request. | Statement / continuation | Contributes bool has_aux_ = false; ///&lt; Whether aux_posture_ is included in the request. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 829 | bool new_version_ = false;  ///&lt; Whether corrected V2 orientation semantics are used. | Statement / continuation | Contributes bool new_version_ = false; ///&lt; Whether corrected V2 orientation semantics are used. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 830 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 831 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 832 | /** @brief Control laws supported by compatible grippers. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 833 | enum class GripperControlMode { | Statement / continuation | Contributes enum class GripperControlMode { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 834 | kPosition = 0, ///&lt; Position control. Motion stops at the target position or | Configuration field | Sets kPosition to 0, ///&lt; Position control. Motion stops at the target position or. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | ///&lt; when the configured reaction-force threshold is reached. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 836 | kForce = 1     ///&lt; Force control. If the target position is not reached, the | Configuration field | Sets kForce to 1 ///&lt; Force control. If the target position is not reached, the. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | ///&lt; gripper keeps applying the configured force. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 838 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 839 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 840 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 841 | * @brief Scaled position, force, and speed parameters for a gripper. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 842 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 843 | * Values are device-specific scaling factors rather than portable SI units. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 844 | * Convert them according to the specifications of the installed gripper. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 845 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 846 | * For the Inspire EG2-4C2 gripper: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 847 | * - Position `0..1000` maps to an opening of approximately `0..77 mm`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 848 | * - Force `0..1000` maps to approximately `0..2 kg`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 849 | * - Speed `0..1000` is dimensionless; the vendor specifies no absolute unit. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 850 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 851 | * The commonly accepted command ranges are position `0..1000`, force | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 852 | * `50..1000`, and speed `1..1000`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 853 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 854 | class GripperMotionParameter { | Statement / continuation | Contributes class GripperMotionParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 855 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 856 | /** @brief Constructs a motion parameter with all values set to zero. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 857 | GripperMotionParameter() = default; | Statement / continuation | Contributes GripperMotionParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 858 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 859 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 860 | * @brief Constructs a gripper motion parameter. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 861 | * @param position Scaled target opening. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 862 | * @param force Scaled force or reaction-force threshold. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 863 | * @param speed Scaled opening/closing speed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 864 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 865 | GripperMotionParameter(const int32_t position, const int32_t force, const int32_t speed) : | Statement / continuation | Contributes GripperMotionParameter(const int32_t position, const int32_t force, const int32_t speed) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 866 | position_(position), force_(force), speed_(speed) { | Statement / continuation | Contributes position_(position), force_(force), speed_(speed) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 867 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 868 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 869 | /** @brief Populates this parameter from JSON. @param json Object containing all three scale values. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 870 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 871 | position_ = json["position"]; | Configuration field | Sets position_ to json["position"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | force_ = json["force"]; | Configuration field | Sets force_ to json["force"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | speed_ = json["speed"]; | Configuration field | Sets speed_ to json["speed"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 875 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 876 | /** @brief Serializes the scale values. @return JSON object with `position`, `force`, and `speed`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 877 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | json["position"] = position_; | Statement / continuation | Contributes json["position"] = position_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 880 | json["force"] = force_; | Statement / continuation | Contributes json["force"] = force_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 881 | json["speed"] = speed_; | Statement / continuation | Contributes json["speed"] = speed_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 882 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 883 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 884 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 885 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | int32_t position_ = 0; ///&lt; Scaled target opening; commonly `0..1000`. | Statement / continuation | Contributes int32_t position_ = 0; ///&lt; Scaled target opening; commonly `0..1000`. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 887 | int32_t force_ = 0;    ///&lt; Scaled force value or threshold; commonly `50..1000`. | Statement / continuation | Contributes int32_t force_ = 0; ///&lt; Scaled force value or threshold; commonly `50..1000`. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 888 | int32_t speed_ = 0;    ///&lt; Scaled motion speed; commonly `1..1000`. | Statement / continuation | Contributes int32_t speed_ = 0; ///&lt; Scaled motion speed; commonly `1..1000`. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 889 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 890 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 891 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 892 | * @brief Request payload for controlling a gripper on either hand. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 893 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 894 | * @note Requires a compatible installed gripper reported by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 895 | * B1LocoClient::GetHands(). The request is refused while the robot is in | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 896 | * damping mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 897 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 898 | class ControlGripperParameter { | Statement / continuation | Contributes class ControlGripperParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 899 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | /** @brief Constructs an empty payload; enum members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 901 | ControlGripperParameter() = default; | Statement / continuation | Contributes ControlGripperParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 902 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 903 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 904 | * @brief Constructs a gripper-control request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 905 | * @param motion_param Target position, force, and speed scales. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 906 | * @param mode Gripper control law. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 907 | * @param hand_index Hand whose gripper is controlled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 908 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 909 | ControlGripperParameter(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) : | Statement / continuation | Contributes ControlGripperParameter(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 910 | motion_param_(motion_param), mode_(mode), hand_index_(hand_index) { | Statement / continuation | Contributes motion_param_(motion_param), mode_(mode), hand_index_(hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 911 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 912 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 913 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | /** @brief Populates this request from JSON. @param json Source object with motion, mode, and hand fields. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 915 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 916 | motion_param_.FromJson(json["motion_param"]); | Statement / continuation | Contributes motion_param_.FromJson(json["motion_param"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 917 | mode_ = static_cast&lt;GripperControlMode&gt;(json["mode"]); | Configuration field | Sets mode_ to static_cast&lt;GripperControlMode&gt;(json["mode"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | hand_index_ = static_cast&lt;HandIndex&gt;(json["hand_index"]); | Configuration field | Sets hand_index_ to static_cast&lt;HandIndex&gt;(json["hand_index"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 920 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 921 | /** @brief Serializes this gripper request. @return Gripper-control JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 922 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 924 | json["motion_param"] = motion_param_.ToJson(); | Statement / continuation | Contributes json["motion_param"] = motion_param_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 925 | json["mode"] = static_cast&lt;int&gt;(mode_); | Statement / continuation | Contributes json["mode"] = static_cast&lt;int&gt;(mode_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 926 | json["hand_index"] = static_cast&lt;int&gt;(hand_index_); | Statement / continuation | Contributes json["hand_index"] = static_cast&lt;int&gt;(hand_index_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 927 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 928 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 929 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 930 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | GripperMotionParameter motion_param_; ///&lt; Target gripper motion parameters. | Statement / continuation | Contributes GripperMotionParameter motion_param_; ///&lt; Target gripper motion parameters. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 932 | GripperControlMode mode_;             ///&lt; Selected gripper control law. | Statement / continuation | Contributes GripperControlMode mode_; ///&lt; Selected gripper control law. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 933 | HandIndex hand_index_;                ///&lt; Hand whose gripper is controlled. | Statement / continuation | Contributes HandIndex hand_index_; ///&lt; Hand whose gripper is controlled. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 934 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 935 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 936 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 937 | * @brief Request payload for moving both hand end effectors synchronously. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 938 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 939 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 940 | class MoveDualHandEndEffectorParameter { | Statement / continuation | Contributes class MoveDualHandEndEffectorParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 941 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | /** @brief Constructs an empty request with a 1000 ms default duration. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 943 | MoveDualHandEndEffectorParameter() = default; | Statement / continuation | Contributes MoveDualHandEndEffectorParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 944 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 945 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 946 | * @brief Constructs a synchronized dual-hand request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 947 | * @param left_target_posture Left-hand target in the base/torso frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 948 | * @param right_target_posture Right-hand target in the base/torso frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 949 | * @param time_millis Requested motion duration in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 950 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 951 | MoveDualHandEndEffectorParameter( | Statement / continuation | Contributes MoveDualHandEndEffectorParameter( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 952 | const Posture &left_target_posture, | Statement / continuation | Contributes const Posture &left_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 953 | const Posture &right_target_posture, | Statement / continuation | Contributes const Posture &right_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 954 | int time_millis) : | Statement / continuation | Contributes int time_millis) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 955 | left_target_posture_(left_target_posture), | Statement / continuation | Contributes left_target_posture_(left_target_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 956 | right_target_posture_(right_target_posture), | Statement / continuation | Contributes right_target_posture_(right_target_posture), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 957 | time_millis_(time_millis) { | Statement / continuation | Contributes time_millis_(time_millis) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 958 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 959 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 960 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 961 | /** @brief Populates this request from JSON. @param json Object containing both postures and `time_millis`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 962 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 963 | left_target_posture_.FromJson(json["left_target_posture"]); | Statement / continuation | Contributes left_target_posture_.FromJson(json["left_target_posture"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 964 | right_target_posture_.FromJson(json["right_target_posture"]); | Statement / continuation | Contributes right_target_posture_.FromJson(json["right_target_posture"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 965 | time_millis_ = json["time_millis"]; | Configuration field | Sets time_millis_ to json["time_millis"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 966 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 967 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 968 | /** @brief Serializes the synchronized request. @return JSON object containing both targets and duration. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 969 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | json["left_target_posture"] = left_target_posture_.ToJson(); | Statement / continuation | Contributes json["left_target_posture"] = left_target_posture_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 972 | json["right_target_posture"] = right_target_posture_.ToJson(); | Statement / continuation | Contributes json["right_target_posture"] = right_target_posture_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 973 | json["time_millis"] = time_millis_; | Statement / continuation | Contributes json["time_millis"] = time_millis_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 974 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 975 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 976 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 977 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 978 | Posture left_target_posture_;  ///&lt; Left-hand target in the base/torso frame. | Statement / continuation | Contributes Posture left_target_posture_; ///&lt; Left-hand target in the base/torso frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 979 | Posture right_target_posture_; ///&lt; Right-hand target in the base/torso frame. | Statement / continuation | Contributes Posture right_target_posture_; ///&lt; Right-hand target in the base/torso frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 980 | int time_millis_ = 1000;       ///&lt; Requested synchronized motion duration. | Statement / continuation | Contributes int time_millis_ = 1000; ///&lt; Requested synchronized motion duration. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 981 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 982 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 983 | /** @brief Request payload for querying a transform between two robot frames. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 984 | class GetFrameTransformParameter { | Statement / continuation | Contributes class GetFrameTransformParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 985 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 986 | /** @brief Constructs an empty payload; frame members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 987 | GetFrameTransformParameter() = default; | Statement / continuation | Contributes GetFrameTransformParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 988 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 989 | /** @brief Constructs a frame-transform query. @param src Source frame. @param dst Destination frame. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 990 | GetFrameTransformParameter(const Frame &src, const Frame &dst) : | Statement / continuation | Contributes GetFrameTransformParameter(const Frame &src, const Frame &dst) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 991 | src_(src), dst_(dst) { | Statement / continuation | Contributes src_(src), dst_(dst) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 992 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 993 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 994 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 995 | /** @brief Populates this query from JSON. @param json Object containing `src` and `dst`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 996 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 997 | src_ = static_cast&lt;Frame&gt;(json["src"]); | Configuration field | Sets src_ to static_cast&lt;Frame&gt;(json["src"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 998 | dst_ = static_cast&lt;Frame&gt;(json["dst"]); | Configuration field | Sets dst_ to static_cast&lt;Frame&gt;(json["dst"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 999 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1000 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1001 | /** @brief Serializes this query. @return JSON object containing source and destination frames. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1002 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | json["src"] = static_cast&lt;int&gt;(src_); | Statement / continuation | Contributes json["src"] = static_cast&lt;int&gt;(src_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1005 | json["dst"] = static_cast&lt;int&gt;(dst_); | Statement / continuation | Contributes json["dst"] = static_cast&lt;int&gt;(dst_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1006 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1007 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1008 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1009 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1010 | Frame src_; ///&lt; Source coordinate frame. | Statement / continuation | Contributes Frame src_; ///&lt; Source coordinate frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1011 | Frame dst_; ///&lt; Destination coordinate frame. | Statement / continuation | Contributes Frame dst_; ///&lt; Destination coordinate frame. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1012 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1013 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1014 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1015 | * @brief Legacy-backend request payload for hand end-effector control mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1016 | * @deprecated The robot-state-manager RPC handler does not implement this ID | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1017 | * and returns kRpcStatusCodeBadRequest. The legacy LocoApiService handler does | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1018 | * implement it on the same locomotion topic. New integrations should not rely | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1019 | * on the operation unless the active server backend is known. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1020 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1021 | class SwitchHandEndEffectorControlModeParameter { | Statement / continuation | Contributes class SwitchHandEndEffectorControlModeParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1022 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1023 | /** @brief Constructs an empty payload; switch_on_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1024 | SwitchHandEndEffectorControlModeParameter() = default; | Statement / continuation | Contributes SwitchHandEndEffectorControlModeParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1025 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1026 | /** @brief Constructs a mode-switch request. @param switch_on `true` to enable end-effector control. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1027 | SwitchHandEndEffectorControlModeParameter(bool switch_on) : | Statement / continuation | Contributes SwitchHandEndEffectorControlModeParameter(bool switch_on) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1028 | switch_on_(switch_on) { | Statement / continuation | Contributes switch_on_(switch_on) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1029 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1030 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1031 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1032 | /** @brief Populates this request from JSON field `switch_on`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1033 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1034 | switch_on_ = json["switch_on"]; | Configuration field | Sets switch_on_ to json["switch_on"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1036 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1037 | /** @brief Serializes the requested state. @return JSON object containing `switch_on`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1038 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | json["switch_on"] = switch_on_; | Statement / continuation | Contributes json["switch_on"] = switch_on_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1041 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1042 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1043 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1044 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1045 | bool switch_on_; ///&lt; Whether hand end-effector control should be enabled. | Statement / continuation | Contributes bool switch_on_; ///&lt; Whether hand end-effector control should be enabled. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1046 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1047 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1048 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1049 | * @brief Scaled command parameters for one dexterous-hand degree of freedom. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1050 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1051 | * The values are device-specific scaling factors. Convert them according to | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1052 | * the installed hand's specification. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1053 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1054 | * For the Inspire RH56 Dexterous Hand: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1055 | * - `seq` `0..5`: little, ring, middle, index, thumb bend, thumb rotation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1056 | * - `angle` `0..1000`: normally closed to open. Approximate RH56 physical | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1057 | *   ranges are 90 to 165 degrees for thumb rotation, -130 to 53.6 degrees for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1058 | *   thumb bend, and 19 to 176.7 degrees for the other fingers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1059 | * - `force`: `0..1500` for thumb axes (approximately 0 to 1.5 kg) and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1060 | *   `0..1000` for other fingers (approximately 0 to 1 kg). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1061 | * - `speed` `0..1000`: dimensionless vendor scale. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1062 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1063 | class DexterousFingerParameter { | Statement / continuation | Contributes class DexterousFingerParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1064 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1065 | /** @brief Constructs an invalid/unselected finger command with zeroed scales. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1066 | DexterousFingerParameter() = default; | Statement / continuation | Contributes DexterousFingerParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1067 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1068 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1069 | * @brief Constructs a dexterous-finger command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1070 | * @param seq Finger/axis sequence number. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1071 | * @param angle Scaled target angle. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1072 | * @param force Scaled target force. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1073 | * @param speed Scaled motion speed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1074 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1075 | DexterousFingerParameter(const int32_t seq, const int32_t angle, | Statement / continuation | Contributes DexterousFingerParameter(const int32_t seq, const int32_t angle, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1076 | const int32_t force, const int32_t speed) : | Statement / continuation | Contributes const int32_t force, const int32_t speed) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1077 | seq_(seq), | Statement / continuation | Contributes seq_(seq), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1078 | angle_(angle), | Statement / continuation | Contributes angle_(angle), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1079 | force_(force), speed_(speed) { | Statement / continuation | Contributes force_(force), speed_(speed) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1080 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1081 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1082 | /** @brief Populates this command from JSON. @param json Object containing `seq`, `angle`, `force`, and `speed`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1083 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1084 | seq_ = json["seq"]; | Configuration field | Sets seq_ to json["seq"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | angle_ = json["angle"]; | Configuration field | Sets angle_ to json["angle"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | force_ = json["force"]; | Configuration field | Sets force_ to json["force"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1087 | speed_ = json["speed"]; | Configuration field | Sets speed_ to json["speed"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1089 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1090 | /** @brief Serializes this finger command. @return JSON object containing all scale values. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1091 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1092 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1093 | json["seq"] = seq_; | Statement / continuation | Contributes json["seq"] = seq_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1094 | json["angle"] = angle_; | Statement / continuation | Contributes json["angle"] = angle_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1095 | json["force"] = force_; | Statement / continuation | Contributes json["force"] = force_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1096 | json["speed"] = speed_; | Statement / continuation | Contributes json["speed"] = speed_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1097 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1098 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1099 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1100 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | int32_t seq_ = -1;  ///&lt; Finger/axis sequence number; `-1` means unselected. | Statement / continuation | Contributes int32_t seq_ = -1; ///&lt; Finger/axis sequence number; `-1` means unselected. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1102 | int32_t angle_ = 0; ///&lt; Scaled target angle. | Statement / continuation | Contributes int32_t angle_ = 0; ///&lt; Scaled target angle. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1103 | int32_t force_ = 0; ///&lt; Scaled target force. | Statement / continuation | Contributes int32_t force_ = 0; ///&lt; Scaled target force. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1104 | int32_t speed_ = 0; ///&lt; Scaled motion speed. | Statement / continuation | Contributes int32_t speed_ = 0; ///&lt; Scaled motion speed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1105 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1107 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1108 | * @brief Request payload for controlling a dexterous hand. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1109 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1110 | * The request contains one command per controlled finger/axis, the target hand, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1111 | * and the installed hand model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1112 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1113 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1114 | * @note Requires a compatible installed dexterous hand reported by | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1115 | * B1LocoClient::GetHands(). The request is refused while the robot is in | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1116 | * damping mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1117 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1118 | class ControlDexterousHandParameter { | Statement / continuation | Contributes class ControlDexterousHandParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1119 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | /** @brief Constructs an empty payload; enum members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1121 | ControlDexterousHandParameter() = default; | Statement / continuation | Contributes ControlDexterousHandParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1123 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1124 | * @brief Constructs a dexterous-hand request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1125 | * @param finger_params Commands for the finger/axes to control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1126 | * @param hand_index Target hand. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1127 | * @param hand_type Installed dexterous-hand model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1128 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1129 | ControlDexterousHandParameter( | Statement / continuation | Contributes ControlDexterousHandParameter( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1130 | const std::vector&lt;DexterousFingerParameter&gt; &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHandType::kInspireHand) : | Statement / continuation | Contributes const std::vector&lt;DexterousFingerParameter&gt; &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHandType::kInspireHand) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1131 | finger_params_(finger_params), | Statement / continuation | Contributes finger_params_(finger_params), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1132 | hand_index_(hand_index), | Statement / continuation | Contributes hand_index_(hand_index), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1133 | hand_type_(hand_type) { | Statement / continuation | Contributes hand_type_(hand_type) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1136 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1137 | * @brief Populates this request from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1138 | * @param json Object containing `finger_params`, `hand_index`, and `hand_type`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1139 | * @note Parsed finger commands are appended to finger_params_; clear the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1140 | * vector before calling when reusing an existing object. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1141 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1142 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1143 | for (auto &finger_param : json["finger_params"]) { | Statement / continuation | Contributes for (auto &finger_param : json["finger_params"]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1144 | DexterousFingerParameter param; | Statement / continuation | Contributes DexterousFingerParameter param; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1145 | param.FromJson(finger_param); | Statement / continuation | Contributes param.FromJson(finger_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1146 | finger_params_.push_back(param); | Statement / continuation | Contributes finger_params_.push_back(param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1148 | hand_index_ = static_cast&lt;HandIndex&gt;(json["hand_index"]); | Configuration field | Sets hand_index_ to static_cast&lt;HandIndex&gt;(json["hand_index"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | hand_type_ = static_cast&lt;BoosterHandType&gt;(json["hand_type"]); | Configuration field | Sets hand_type_ to static_cast&lt;BoosterHandType&gt;(json["hand_type"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1152 | /** @brief Serializes this hand request. @return JSON object containing finger commands and hand metadata. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1153 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1155 | for (auto &finger_param : finger_params_) { | Statement / continuation | Contributes for (auto &finger_param : finger_params_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1156 | json["finger_params"].push_back(finger_param.ToJson()); | Statement / continuation | Contributes json["finger_params"].push_back(finger_param.ToJson()); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1157 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1158 | json["hand_index"] = static_cast&lt;int&gt;(hand_index_); | Statement / continuation | Contributes json["hand_index"] = static_cast&lt;int&gt;(hand_index_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1159 | json["hand_type"] = static_cast&lt;int&gt;(hand_type_); | Statement / continuation | Contributes json["hand_type"] = static_cast&lt;int&gt;(hand_type_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1160 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1163 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1164 | std::vector&lt;DexterousFingerParameter&gt; finger_params_; ///&lt; Commands for individual finger/axes. | Configuration field | Sets std to :vector&lt;DexterousFingerParameter&gt; finger_params_; ///&lt; Commands for individual finger/axes.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1165 | HandIndex hand_index_;                                ///&lt; Target left or right hand. | Statement / continuation | Contributes HandIndex hand_index_; ///&lt; Target left or right hand. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1166 | BoosterHandType hand_type_;                           ///&lt; Installed dexterous-hand model. | Statement / continuation | Contributes BoosterHandType hand_type_; ///&lt; Installed dexterous-hand model. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1167 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1169 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1170 | * @brief Identifiers for built-in upper-body dances and gestures. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1171 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1172 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1173 | enum class DanceId { | Statement / continuation | Contributes enum class DanceId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1174 | kNewYear = 0,          ///&lt; New Year dance. | Configuration field | Sets kNewYear to 0, ///&lt; New Year dance.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | kNezha = 1,            ///&lt; Nezha dance. | Configuration field | Sets kNezha to 1, ///&lt; Nezha dance.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1176 | kTowardsFuture = 2,    ///&lt; Towards Future dance. | Configuration field | Sets kTowardsFuture to 2, ///&lt; Towards Future dance.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1177 | kDabbingGesture = 3,   ///&lt; Dabbing gesture. | Configuration field | Sets kDabbingGesture to 3, ///&lt; Dabbing gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1178 | kUltramanGesture = 4,  ///&lt; Ultraman gesture. | Configuration field | Sets kUltramanGesture to 4, ///&lt; Ultraman gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | kRespectGesture = 5,   ///&lt; Respect gesture. | Configuration field | Sets kRespectGesture to 5, ///&lt; Respect gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1180 | kCheeringGesture = 6,  ///&lt; Cheering gesture. | Configuration field | Sets kCheeringGesture to 6, ///&lt; Cheering gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1181 | kLuckyCatGesture = 7,  ///&lt; Lucky-cat gesture. | Configuration field | Sets kLuckyCatGesture to 7, ///&lt; Lucky-cat gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1182 | kStop = 1000,          ///&lt; Stop the current upper-body dance or gesture. | Configuration field | Sets kStop to 1000, ///&lt; Stop the current upper-body dance or gesture.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1185 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1186 | * @brief Request payload for selecting an upper-body dance or gesture. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1187 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1188 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1189 | class DanceParameter { | Statement / continuation | Contributes class DanceParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1190 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1191 | /** @brief Constructs an empty payload; dance_id_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1192 | DanceParameter() = default; | Statement / continuation | Contributes DanceParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1194 | /** @brief Constructs a dance request. @param dance_id Dance, gesture, or stop command. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1195 | DanceParameter(DanceId dance_id) : | Statement / continuation | Contributes DanceParameter(DanceId dance_id) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1196 | dance_id_(dance_id) { | Statement / continuation | Contributes dance_id_(dance_id) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1199 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1200 | /** @brief Populates this request from JSON field `dance_id`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1201 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1202 | dance_id_ = json["dance_id"]; | Configuration field | Sets dance_id_ to json["dance_id"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1203 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1205 | /** @brief Serializes the selected dance. @return JSON object containing `dance_id`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1206 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1207 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1208 | json["dance_id"] = dance_id_; | Statement / continuation | Contributes json["dance_id"] = dance_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1209 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1212 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | DanceId dance_id_; ///&lt; Dance, gesture, or stop command. | Statement / continuation | Contributes DanceId dance_id_; ///&lt; Dance, gesture, or stop command. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1214 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1216 | /** @brief Request payload for playing an audio file on the robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1217 | class PlaySoundParameter { | Statement / continuation | Contributes class PlaySoundParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1218 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1219 | /** @brief Constructs a request with an empty file path. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1220 | PlaySoundParameter() = default; | Statement / continuation | Contributes PlaySoundParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1222 | /** @brief Constructs a sound-playback request. @param sound_file_path Path visible to the robot service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1223 | PlaySoundParameter(const std::string &sound_file_path) : | Statement / continuation | Contributes PlaySoundParameter(const std::string &sound_file_path) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1224 | sound_file_path_(sound_file_path) { | Statement / continuation | Contributes sound_file_path_(sound_file_path) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1225 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1227 | /** @brief Populates this request from JSON field `sound_file_path`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1228 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1229 | sound_file_path_ = json["sound_file_path"]; | Configuration field | Sets sound_file_path_ to json["sound_file_path"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1230 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1231 | /** @brief Serializes the audio file path. @return JSON object containing `sound_file_path`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1232 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | json["sound_file_path"] = sound_file_path_; | Statement / continuation | Contributes json["sound_file_path"] = sound_file_path_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1235 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1238 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1239 | std::string sound_file_path_; ///&lt; Audio file path resolved by the robot service. | Configuration field | Sets std to :string sound_file_path_; ///&lt; Audio file path resolved by the robot service.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1242 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1243 | * @brief Request payload for replaying a recorded trajectory file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1244 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1245 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1246 | class ReplayTrajectoryParameter { | Statement / continuation | Contributes class ReplayTrajectoryParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1247 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1248 | /** @brief Constructs a request with an empty trajectory path. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1249 | ReplayTrajectoryParameter() = default; | Statement / continuation | Contributes ReplayTrajectoryParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1251 | /** @brief Constructs a replay request. @param traj_file_path Trajectory file path visible to the robot service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1252 | ReplayTrajectoryParameter(const std::string &traj_file_path) : | Statement / continuation | Contributes ReplayTrajectoryParameter(const std::string &traj_file_path) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1253 | traj_file_path_(traj_file_path) { | Statement / continuation | Contributes traj_file_path_(traj_file_path) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1256 | /** @brief Populates this request from JSON field `traj_file_path`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1257 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1258 | traj_file_path_ = json["traj_file_path"]; | Configuration field | Sets traj_file_path_ to json["traj_file_path"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1259 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1261 | /** @brief Serializes the trajectory path. @return JSON object containing `traj_file_path`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1262 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1263 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | json["traj_file_path"] = traj_file_path_; | Statement / continuation | Contributes json["traj_file_path"] = traj_file_path_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1265 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1266 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1268 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1269 | std::string traj_file_path_; ///&lt; Trajectory file path resolved by the robot service. | Configuration field | Sets std to :string traj_file_path_; ///&lt; Trajectory file path resolved by the robot service.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1270 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1272 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1273 | * @brief Request payload for enabling or disabling zero-torque drag mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1274 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1275 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1276 | class ZeroTorqueDragParameter { | Statement / continuation | Contributes class ZeroTorqueDragParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1277 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | /** @brief Constructs a request with drag mode disabled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1279 | ZeroTorqueDragParameter() = default; | Statement / continuation | Contributes ZeroTorqueDragParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1281 | /** @brief Constructs a zero-torque drag request. @param enable `true` to enable drag mode. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1282 | ZeroTorqueDragParameter(bool enable) : | Statement / continuation | Contributes ZeroTorqueDragParameter(bool enable) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1283 | enable_(enable) { | Statement / continuation | Contributes enable_(enable) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1286 | /** @brief Populates this request from JSON field `enable`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1287 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1288 | enable_ = json["enable"]; | Configuration field | Sets enable_ to json["enable"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1291 | /** @brief Serializes the requested state. @return JSON object containing `enable`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1292 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1293 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1294 | json["enable"] = enable_; | Statement / continuation | Contributes json["enable"] = enable_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1295 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1298 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1299 | bool enable_ = false; ///&lt; Whether zero-torque drag mode should be enabled. | Statement / continuation | Contributes bool enable_ = false; ///&lt; Whether zero-torque drag mode should be enabled. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1300 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1302 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1303 | * @brief Request payload for starting or stopping trajectory recording. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1304 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1305 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1306 | class RecordTrajectoryParameter { | Statement / continuation | Contributes class RecordTrajectoryParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1307 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1308 | /** @brief Constructs a request with recording disabled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1309 | RecordTrajectoryParameter() = default; | Statement / continuation | Contributes RecordTrajectoryParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1311 | /** @brief Constructs a recording request. @param enable `true` to start; `false` to stop. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1312 | RecordTrajectoryParameter(bool enable) : | Statement / continuation | Contributes RecordTrajectoryParameter(bool enable) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1313 | enable_(enable) { | Statement / continuation | Contributes enable_(enable) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1314 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1316 | /** @brief Populates this request from JSON field `enable`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1317 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1318 | enable_ = json["enable"]; | Configuration field | Sets enable_ to json["enable"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1321 | /** @brief Serializes the requested recording state. @return JSON object containing `enable`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1322 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1323 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | json["enable"] = enable_; | Statement / continuation | Contributes json["enable"] = enable_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1325 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1326 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1328 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | bool enable_ = false; ///&lt; Whether trajectory recording should be active. | Statement / continuation | Contributes bool enable_ = false; ///&lt; Whether trajectory recording should be active. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1330 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1332 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1333 | * @brief Identifiers for built-in whole-body dance trajectories. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1334 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1335 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1336 | * @note Values 0 through 9 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1337 | * @note kBowAndArrow and kCharlestonDance supported model: T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1338 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1339 | enum class WholeBodyDanceId { | Statement / continuation | Contributes enum class WholeBodyDanceId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1340 | kArbicDance = 0,          ///&lt; Arabic dance trajectory; supported model: K1. | Configuration field | Sets kArbicDance to 0, ///&lt; Arabic dance trajectory; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1341 | kMichaelDance1 = 1,       ///&lt; Michael dance, part 1; supported model: K1. | Configuration field | Sets kMichaelDance1 to 1, ///&lt; Michael dance, part 1; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1342 | kMichaelDance2 = 2,       ///&lt; Michael dance, part 2; supported model: K1. | Configuration field | Sets kMichaelDance2 to 2, ///&lt; Michael dance, part 2; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1343 | kMichaelDance3 = 3,       ///&lt; Michael dance, part 3; supported model: K1. | Configuration field | Sets kMichaelDance3 to 3, ///&lt; Michael dance, part 3; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1344 | kBoxingStyleKick = 5,     ///&lt; Boxing-style kick trajectory; supported model: K1. | Configuration field | Sets kBoxingStyleKick to 5, ///&lt; Boxing-style kick trajectory; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1345 | kRoundhouseKick = 6,      ///&lt; Roundhouse-kick trajectory; supported model: K1. | Configuration field | Sets kRoundhouseKick to 6, ///&lt; Roundhouse-kick trajectory; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1346 | kShanHeGuRenDance = 7,    ///&lt; Shan He Gu Ren dance trajectory; supported model: K1. | Configuration field | Sets kShanHeGuRenDance to 7, ///&lt; Shan He Gu Ren dance trajectory; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | kGaiGeChunFengDance = 8,  ///&lt; Gai Ge Chun Feng dance trajectory; supported model: K1. | Configuration field | Sets kGaiGeChunFengDance to 8, ///&lt; Gai Ge Chun Feng dance trajectory; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1348 | kMichaelDance1And2 = 9,   ///&lt; Combined Michael dance parts 1 and 2; supported model: K1. | Configuration field | Sets kMichaelDance1And2 to 9, ///&lt; Combined Michael dance parts 1 and 2; supported model: K1.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1349 | kBowAndArrow = 10,        ///&lt; Bow-and-arrow trajectory; supported model: T2. | Configuration field | Sets kBowAndArrow to 10, ///&lt; Bow-and-arrow trajectory; supported model: T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1350 | kCharlestonDance = 11,    ///&lt; Charleston dance trajectory; supported model: T2. | Configuration field | Sets kCharlestonDance to 11, ///&lt; Charleston dance trajectory; supported model: T2.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1351 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1353 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1354 | * @brief Request payload for selecting a whole-body dance trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1355 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1356 | * @note Availability is determined by the selected WholeBodyDanceId value. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1357 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1358 | class WholeBodyDanceParameter { | Statement / continuation | Contributes class WholeBodyDanceParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1359 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1360 | /** @brief Constructs an empty payload; dance_id_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1361 | WholeBodyDanceParameter() = default; | Statement / continuation | Contributes WholeBodyDanceParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1363 | /** @brief Constructs a whole-body dance request. @param dance_id Trajectory to execute. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1364 | WholeBodyDanceParameter(WholeBodyDanceId dance_id) : | Statement / continuation | Contributes WholeBodyDanceParameter(WholeBodyDanceId dance_id) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1365 | dance_id_(dance_id) { | Statement / continuation | Contributes dance_id_(dance_id) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1366 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1368 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1369 | /** @brief Populates this request from JSON field `dance_id`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1370 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1371 | dance_id_ = json["dance_id"]; | Configuration field | Sets dance_id_ to json["dance_id"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1372 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1374 | /** @brief Serializes the selected trajectory. @return JSON object containing `dance_id`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1375 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1376 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1377 | json["dance_id"] = dance_id_; | Statement / continuation | Contributes json["dance_id"] = dance_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1378 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1379 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1381 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1382 | WholeBodyDanceId dance_id_; ///&lt; Whole-body trajectory to execute. | Statement / continuation | Contributes WholeBodyDanceId dance_id_; ///&lt; Whole-body trajectory to execute. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1383 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1385 | /** @brief Request payload for starting or stopping upper-body custom control. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1386 | class UpperBodyCustomControlParameter { | Statement / continuation | Contributes class UpperBodyCustomControlParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1387 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1388 | /** @brief Constructs an empty payload; start_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1389 | UpperBodyCustomControlParameter() = default; | Statement / continuation | Contributes UpperBodyCustomControlParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1391 | /** @brief Constructs an upper-body control request. @param start `true` to start; `false` to stop. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1392 | UpperBodyCustomControlParameter(bool start) : | Statement / continuation | Contributes UpperBodyCustomControlParameter(bool start) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1393 | start_(start) { | Statement / continuation | Contributes start_(start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1394 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1396 | /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1397 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1398 | start_ = json["start"]; | Configuration field | Sets start_ to json["start"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1399 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1401 | /** @brief Serializes the requested state. @return JSON object containing `start`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1402 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1403 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1404 | json["start"] = start_; | Statement / continuation | Contributes json["start"] = start_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1405 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1406 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1408 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1409 | bool start_; ///&lt; Whether upper-body custom control should be active. | Statement / continuation | Contributes bool start_; ///&lt; Whether upper-body custom control should be active. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1410 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1412 | /** @brief Joint-index conventions supported by custom trained models. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1413 | enum class JointOrder { | Statement / continuation | Contributes enum class JointOrder { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1414 | kMuJoCo = 0,  ///&lt; Joint order used by MuJoCo training environments. | Configuration field | Sets kMuJoCo to 0, ///&lt; Joint order used by MuJoCo training environments.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1415 | kIsaacLab = 1, ///&lt; Joint order used by Isaac Lab training environments. | Configuration field | Sets kIsaacLab to 1, ///&lt; Joint order used by Isaac Lab training environments.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1416 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1418 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1419 | * @brief Per-model control gains and action scales for a trained trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1420 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1421 | * Each vector is ordered according to CustomModel::joint_order_. Multiple | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1422 | * entries may be supplied in CustomModel::params_ when the model requires more | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1423 | * than one parameter set. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1424 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1425 | class CustomModelParams { | Statement / continuation | Contributes class CustomModelParams { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1426 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1427 | /** @brief Constructs an empty parameter set. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1428 | CustomModelParams() = default; | Statement / continuation | Contributes CustomModelParams() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1430 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1431 | * @brief Constructs a trained-model parameter set. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1432 | * @param action_scale Per-joint action scaling factors. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1433 | * @param kp Per-joint proportional gains. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1434 | * @param kd Per-joint derivative gains. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1435 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1436 | CustomModelParams(const std::vector&lt;double&gt; &action_scale, | Statement / continuation | Contributes CustomModelParams(const std::vector&lt;double&gt; &action_scale, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1437 | const std::vector&lt;double&gt; &kp, | Statement / continuation | Contributes const std::vector&lt;double&gt; &kp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1438 | const std::vector&lt;double&gt; &kd) : | Statement / continuation | Contributes const std::vector&lt;double&gt; &kd) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1439 | action_scale_(action_scale), | Statement / continuation | Contributes action_scale_(action_scale), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1440 | kp_(kp), kd_(kd) { | Statement / continuation | Contributes kp_(kp), kd_(kd) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1441 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1443 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1444 | * @brief Populates fields present in a JSON object. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1445 | * @param json Source object. Missing arrays leave the corresponding member unchanged. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1446 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1447 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1448 | if (json.contains("action_scale")) { | Statement / continuation | Contributes if (json.contains("action_scale")) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1449 | action_scale_ = json["action_scale"].get&lt;std::vector&lt;double&gt;&gt;(); | Configuration field | Sets action_scale_ to json["action_scale"].get&lt;std::vector&lt;double&gt;&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1450 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1451 | if (json.contains("kp")) { | Statement / continuation | Contributes if (json.contains("kp")) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1452 | kp_ = json["kp"].get&lt;std::vector&lt;double&gt;&gt;(); | Configuration field | Sets kp_ to json["kp"].get&lt;std::vector&lt;double&gt;&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1453 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1454 | if (json.contains("kd")) { | Statement / continuation | Contributes if (json.contains("kd")) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1455 | kd_ = json["kd"].get&lt;std::vector&lt;double&gt;&gt;(); | Configuration field | Sets kd_ to json["kd"].get&lt;std::vector&lt;double&gt;&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1457 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1459 | /** @brief Serializes all model parameters. @return JSON object containing `action_scale`, `kp`, and `kd`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1460 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1461 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1462 | json["action_scale"] = action_scale_; | Statement / continuation | Contributes json["action_scale"] = action_scale_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1463 | json["kp"] = kp_; | Statement / continuation | Contributes json["kp"] = kp_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1464 | json["kd"] = kd_; | Statement / continuation | Contributes json["kd"] = kd_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1465 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1466 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1468 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1469 | std::vector&lt;double&gt; action_scale_; ///&lt; Per-joint action scaling factors. | Configuration field | Sets std to :vector&lt;double&gt; action_scale_; ///&lt; Per-joint action scaling factors.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1470 | std::vector&lt;double&gt; kp_;           ///&lt; Per-joint proportional gains. | Configuration field | Sets std to :vector&lt;double&gt; kp_; ///&lt; Per-joint proportional gains.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1471 | std::vector&lt;double&gt; kd_;           ///&lt; Per-joint derivative gains. | Configuration field | Sets std to :vector&lt;double&gt; kd_; ///&lt; Per-joint derivative gains.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1472 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1473 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1474 | /** @brief Model file and runtime parameters used by a custom trained trajectory. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1475 | class CustomModel { | Statement / continuation | Contributes class CustomModel { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1476 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1477 | /** @brief Constructs an empty model using MuJoCo joint order. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1478 | CustomModel() = default; | Statement / continuation | Contributes CustomModel() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1480 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1481 | * @brief Constructs a custom model description. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1482 | * @param file_path Model file path visible to the robot service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1483 | * @param params One or more control parameter sets. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1484 | * @param joint_order Joint-index convention used by the model and vectors. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1485 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1486 | CustomModel(const std::string &file_path, | Statement / continuation | Contributes CustomModel(const std::string &file_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1487 | const std::vector&lt;CustomModelParams&gt; &params, | Statement / continuation | Contributes const std::vector&lt;CustomModelParams&gt; &params, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1488 | JointOrder joint_order) : | Statement / continuation | Contributes JointOrder joint_order) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1489 | file_path_(file_path), | Statement / continuation | Contributes file_path_(file_path), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1490 | params_(params), | Statement / continuation | Contributes params_(params), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1491 | joint_order_(joint_order) { | Statement / continuation | Contributes joint_order_(joint_order) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1492 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1494 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1495 | * @brief Populates this model from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1496 | * @param json Object containing `file_path`, optional array `params`, and `joint_order`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1497 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1498 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1499 | file_path_ = json["file_path"]; | Configuration field | Sets file_path_ to json["file_path"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1500 | params_.clear(); | Statement / continuation | Contributes params_.clear(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1501 | if (json.contains("params") && json["params"].is_array()) { | Statement / continuation | Contributes if (json.contains("params") && json["params"].is_array()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1502 | for (auto &item : json["params"]) { | Statement / continuation | Contributes for (auto &item : json["params"]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1503 | CustomModelParams p; | Statement / continuation | Contributes CustomModelParams p; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1504 | p.FromJson(item); | Statement / continuation | Contributes p.FromJson(item); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1505 | params_.push_back(p); | Statement / continuation | Contributes params_.push_back(p); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1506 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1507 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1508 | joint_order_ = static_cast&lt;JointOrder&gt;(json["joint_order"]); | Configuration field | Sets joint_order_ to static_cast&lt;JointOrder&gt;(json["joint_order"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1509 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1511 | /** @brief Serializes this model description. @return JSON object containing file, parameters, and joint order. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1512 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1513 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1514 | json["file_path"] = file_path_; | Statement / continuation | Contributes json["file_path"] = file_path_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1515 | json["params"] = nlohmann::json::array(); | Statement / continuation | Contributes json["params"] = nlohmann::json::array(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1516 | for (const auto &p : params_) { | Statement / continuation | Contributes for (const auto &p : params_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1517 | json["params"].push_back(p.ToJson()); | Statement / continuation | Contributes json["params"].push_back(p.ToJson()); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1518 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1519 | json["joint_order"] = static_cast&lt;int&gt;(joint_order_); | Statement / continuation | Contributes json["joint_order"] = static_cast&lt;int&gt;(joint_order_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1520 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1521 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1522 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1523 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1524 | std::string file_path_;                 ///&lt; Model file path resolved by the robot service. | Configuration field | Sets std to :string file_path_; ///&lt; Model file path resolved by the robot service.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1525 | std::vector&lt;CustomModelParams&gt; params_; ///&lt; Runtime control parameter sets. | Configuration field | Sets std to :vector&lt;CustomModelParams&gt; params_; ///&lt; Runtime control parameter sets.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1526 | JointOrder joint_order_ = JointOrder::kMuJoCo; ///&lt; Joint-index convention. | Statement / continuation | Contributes JointOrder joint_order_ = JointOrder::kMuJoCo; ///&lt; Joint-index convention. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1527 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1528 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1529 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1530 | * @brief Complete load request for a custom trained trajectory and its model. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1531 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1532 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1533 | class CustomTrainedTraj { | Statement / continuation | Contributes class CustomTrainedTraj { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1534 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1535 | /** @brief Constructs an empty trajectory request. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1536 | CustomTrainedTraj() = default; | Statement / continuation | Contributes CustomTrainedTraj() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1537 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1538 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1539 | * @brief Constructs a custom trained-trajectory request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1540 | * @param traj_file_path Trajectory file path visible to the robot service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1541 | * @param model Model and control configuration used to replay the trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1542 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1543 | CustomTrainedTraj(const std::string &traj_file_path, const CustomModel &model) : | Statement / continuation | Contributes CustomTrainedTraj(const std::string &traj_file_path, const CustomModel &model) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1544 | traj_file_path_(traj_file_path), | Statement / continuation | Contributes traj_file_path_(traj_file_path), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1545 | model_(model) { | Statement / continuation | Contributes model_(model) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1546 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1547 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1548 | /** @brief Populates this request from JSON. @param json Object containing `traj_file_path` and `model`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1549 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1550 | traj_file_path_ = json["traj_file_path"]; | Configuration field | Sets traj_file_path_ to json["traj_file_path"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1551 | model_.FromJson(json["model"]); | Statement / continuation | Contributes model_.FromJson(json["model"]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1552 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1553 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1554 | /** @brief Serializes the trajectory and model. @return Complete load-request JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1555 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1556 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1557 | json["traj_file_path"] = traj_file_path_; | Statement / continuation | Contributes json["traj_file_path"] = traj_file_path_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1558 | json["model"] = model_.ToJson(); | Statement / continuation | Contributes json["model"] = model_.ToJson(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1559 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1560 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1561 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1562 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1563 | std::string traj_file_path_; ///&lt; Trajectory file path resolved by the robot service. | Configuration field | Sets std to :string traj_file_path_; ///&lt; Trajectory file path resolved by the robot service.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1564 | CustomModel model_;          ///&lt; Model and runtime control configuration. | Statement / continuation | Contributes CustomModel model_; ///&lt; Model and runtime control configuration. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1565 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1566 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1567 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1568 | * @brief Response returned after loading a custom trained trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1569 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1570 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1571 | class LoadCustomTrainedTrajResponse { | Statement / continuation | Contributes class LoadCustomTrainedTrajResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1572 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1573 | /** @brief Constructs an empty response. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1574 | LoadCustomTrainedTrajResponse() = default; | Statement / continuation | Contributes LoadCustomTrainedTrajResponse() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1575 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1576 | /** @brief Populates this response from JSON field `tid`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1577 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1578 | tid_ = json["tid"]; | Configuration field | Sets tid_ to json["tid"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1579 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1580 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1581 | /** @brief Serializes the trajectory identifier. @return JSON object containing `tid`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1582 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1583 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1584 | json["tid"] = tid_; | Statement / continuation | Contributes json["tid"] = tid_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1585 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1586 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1587 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1588 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1589 | std::string tid_; ///&lt; Service-assigned trajectory identifier, normally a UUID. | Configuration field | Sets std to :string tid_; ///&lt; Service-assigned trajectory identifier, normally a UUID.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1590 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1592 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1593 | * @brief Request payload that addresses a previously loaded trained trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1594 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1595 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1596 | class CustomTrainedTrajParameter { | Statement / continuation | Contributes class CustomTrainedTrajParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1597 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1598 | /** @brief Constructs a request with an empty trajectory identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1599 | CustomTrainedTrajParameter() = default; | Statement / continuation | Contributes CustomTrainedTrajParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1600 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1601 | /** @brief Constructs a trajectory-addressing request. @param tid Identifier returned by the load operation. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1602 | CustomTrainedTrajParameter(const std::string &tid) : | Statement / continuation | Contributes CustomTrainedTrajParameter(const std::string &tid) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1603 | tid_(tid) { | Statement / continuation | Contributes tid_(tid) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1604 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1605 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1606 | /** @brief Populates this request from JSON field `tid`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1607 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1608 | tid_ = json["tid"]; | Configuration field | Sets tid_ to json["tid"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1609 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1610 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1611 | /** @brief Serializes the trajectory identifier. @return JSON object containing `tid`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1612 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1613 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1614 | json["tid"] = tid_; | Statement / continuation | Contributes json["tid"] = tid_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1615 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1616 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1617 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1618 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1619 | std::string tid_; ///&lt; Identifier of a loaded custom trained trajectory. | Configuration field | Sets std to :string tid_; ///&lt; Identifier of a loaded custom trained trajectory.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1620 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1622 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1623 | * @brief Response describing trained-trajectory execution state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1624 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1625 | * For a custom trajectory, traj_id_ is the UUID returned by the load operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1626 | * For a built-in trajectory, it is a stable public action or dance identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1627 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1628 | class GetTrainedTrajStatusResponse { | Statement / continuation | Contributes class GetTrainedTrajStatusResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1629 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1630 | /** @brief Constructs an idle response with an empty trajectory identifier. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1631 | GetTrainedTrajStatusResponse() = default; | Statement / continuation | Contributes GetTrainedTrajStatusResponse() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1632 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1633 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1634 | * @brief Populates this response from JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1635 | * @param json Object containing `status`; missing `traj_id` becomes an empty string. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1636 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1637 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1638 | status_ = static_cast&lt;booster::robot::TrainedTrajStatus&gt;(json["status"]); | Configuration field | Sets status_ to static_cast&lt;booster::robot::TrainedTrajStatus&gt;(json["status"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1639 | traj_id_ = json.value("traj_id", ""); | Configuration field | Sets traj_id_ to json.value("traj_id", "");. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1640 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1641 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1642 | /** @brief Serializes the execution state. @return JSON object containing `status` and `traj_id`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1643 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1644 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1645 | json["status"] = static_cast&lt;int&gt;(status_); | Statement / continuation | Contributes json["status"] = static_cast&lt;int&gt;(status_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1646 | json["traj_id"] = traj_id_; | Statement / continuation | Contributes json["traj_id"] = traj_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1647 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1648 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1649 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1650 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1651 | booster::robot::TrainedTrajStatus status_ = | Configuration field | Sets booster to :robot::TrainedTrajStatus status_ =. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1652 | booster::robot::TrainedTrajStatus::kIdle; ///&lt; Current trained-trajectory state. | Configuration field | Sets booster to :robot::TrainedTrajStatus::kIdle; ///&lt; Current trained-trajectory state.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1653 | std::string traj_id_; ///&lt; Active trajectory ID, or empty when no trajectory is identified. | Configuration field | Sets std to :string traj_id_; ///&lt; Active trajectory ID, or empty when no trajectory is identified.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1654 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1656 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1657 | * @brief Requested implementations of the visual side-foot kick. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1658 | * @note The server does not reject either value by robot model. kV1 requests | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1659 | * the base visual-kick path. kV2 uses the WBC path when enabled by the factory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1660 | * software and otherwise falls back to the configured non-WBC path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1661 | * Missing or unreachable motions return kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1662 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1663 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1664 | enum class VisualKickVersion { | Statement / continuation | Contributes enum class VisualKickVersion { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1665 | kV1 = 0, ///&lt; Requests the base visual-kick path. | Configuration field | Sets kV1 to 0, ///&lt; Requests the base visual-kick path.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1666 | kV2 = 1, ///&lt; Uses WBC toggle tasks or the configured non-WBC fallback path. | Configuration field | Sets kV2 to 1, ///&lt; Uses WBC toggle tasks or the configured non-WBC fallback path.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1667 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1668 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1669 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1670 | * @brief Request payload for starting or stopping the visual side-foot kick. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1671 | * @note Runtime behavior is determined by the factory gait capability and the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1672 | * motions registered in the robot software, not by a model-name gate. Detect | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1673 | * an unavailable path through kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1674 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1675 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1676 | class VisualKickParameter { | Statement / continuation | Contributes class VisualKickParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1677 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1678 | /** @brief Constructs an empty payload; members are not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1679 | VisualKickParameter() = default; | Statement / continuation | Contributes VisualKickParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1680 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1681 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1682 | * @brief Constructs a visual-kick request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1683 | * @param start `true` to start the action; `false` to stop it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1684 | * @param version Visual-kick behavior implementation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1685 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1686 | VisualKickParameter(bool start, VisualKickVersion version = VisualKickVersion::kV1) : | Statement / continuation | Contributes VisualKickParameter(bool start, VisualKickVersion version = VisualKickVersion::kV1) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1687 | start_(start), version_(version) { | Statement / continuation | Contributes start_(start), version_(version) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1688 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1689 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1690 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1691 | /** @brief Populates this request from JSON fields `start` and `version`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1692 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1693 | start_ = json["start"]; | Configuration field | Sets start_ to json["start"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1694 | version_ = static_cast&lt;VisualKickVersion&gt;(json["version"]); | Configuration field | Sets version_ to static_cast&lt;VisualKickVersion&gt;(json["version"]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1695 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1696 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1697 | /** @brief Serializes the action state and version. @return Visual-kick request JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1698 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1699 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1700 | json["start"] = start_; | Statement / continuation | Contributes json["start"] = start_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1701 | json["version"] = static_cast&lt;int&gt;(version_); | Statement / continuation | Contributes json["version"] = static_cast&lt;int&gt;(version_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1702 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1703 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1704 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1705 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1706 | bool start_;                ///&lt; Whether the visual-kick action should run. | Statement / continuation | Contributes bool start_; ///&lt; Whether the visual-kick action should run. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1707 | VisualKickVersion version_; ///&lt; Visual-kick behavior implementation. | Statement / continuation | Contributes VisualKickVersion version_; ///&lt; Visual-kick behavior implementation. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1708 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1709 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1710 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1711 | * @brief Request payload for entering or leaving the lion-dance preparation pose. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1712 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1713 | * The preparation pose is entered from walking mode and is the safe transition | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1714 | * point for LionDanceMoveParameter and LionDanceStartParameter operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1715 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1716 | * @note Supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1717 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1718 | class LionDancePrepareParameter { | Statement / continuation | Contributes class LionDancePrepareParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1719 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1720 | /** @brief Constructs an empty payload; start_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1721 | LionDancePrepareParameter() = default; | Statement / continuation | Contributes LionDancePrepareParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1722 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1723 | /** @brief Constructs a preparation request. @param start `true` to enter; `false` to leave the pose. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1724 | LionDancePrepareParameter(bool start) : | Statement / continuation | Contributes LionDancePrepareParameter(bool start) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1725 | start_(start) { | Statement / continuation | Contributes start_(start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1726 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1727 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1728 | /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1729 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1730 | start_ = json["start"]; | Configuration field | Sets start_ to json["start"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1731 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1732 | /** @brief Serializes the requested state. @return JSON object containing `start`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1733 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1734 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1735 | json["start"] = start_; | Statement / continuation | Contributes json["start"] = start_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1736 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1737 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1738 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1739 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1740 | bool start_; ///&lt; Whether the robot should enter the preparation pose. | Statement / continuation | Contributes bool start_; ///&lt; Whether the robot should enter the preparation pose. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1741 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1742 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1743 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1744 | * @brief Request payload for starting or stopping lion-dance locomotion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1745 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1746 | * Enter this behavior only from the lion-dance preparation pose or walking | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1747 | * gait. It may transition to a lion-dance routine. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1748 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1749 | * @note Supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1750 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1751 | class LionDanceMoveParameter { | Statement / continuation | Contributes class LionDanceMoveParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1752 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1753 | /** @brief Constructs an empty payload; start_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1754 | LionDanceMoveParameter() = default; | Statement / continuation | Contributes LionDanceMoveParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1755 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1756 | /** @brief Constructs a locomotion request. @param start `true` to start; `false` to stop. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1757 | LionDanceMoveParameter(bool start) : | Statement / continuation | Contributes LionDanceMoveParameter(bool start) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1758 | start_(start) { | Statement / continuation | Contributes start_(start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1759 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1760 | /** @brief Populates this request from JSON field `start`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1761 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1762 | start_ = json["start"]; | Configuration field | Sets start_ to json["start"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1763 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1764 | /** @brief Serializes the requested state. @return JSON object containing `start`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1765 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1766 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1767 | json["start"] = start_; | Statement / continuation | Contributes json["start"] = start_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1768 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1769 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1770 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1771 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1772 | bool start_; ///&lt; Whether lion-dance locomotion should be active. | Statement / continuation | Contributes bool start_; ///&lt; Whether lion-dance locomotion should be active. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1773 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1774 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1775 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1776 | * @brief Request payload for starting a specific lion-dance routine. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1777 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1778 | * @warning Start a routine only from the lion-dance preparation or movement | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1779 | * state. Entering from another state can create discontinuous arm commands and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1780 | * presents a safety and hardware-damage risk. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1781 | * @note Supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1782 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1783 | class LionDanceStartParameter { | Statement / continuation | Contributes class LionDanceStartParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1784 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1785 | /** @brief Constructs an empty payload; dance_idx_ is not initialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1786 | LionDanceStartParameter() = default; | Statement / continuation | Contributes LionDanceStartParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1787 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1788 | /** @brief Constructs a lion-dance request. @param dance_idx Service-defined lion-dance routine index. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1789 | LionDanceStartParameter(int dance_idx) : | Statement / continuation | Contributes LionDanceStartParameter(int dance_idx) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1790 | dance_idx_(dance_idx) { | Statement / continuation | Contributes dance_idx_(dance_idx) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1791 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1792 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1793 | /** @brief Populates this request from JSON field `dance_idx`. @param json Source JSON object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1794 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1795 | dance_idx_ = json["dance_idx"]; | Configuration field | Sets dance_idx_ to json["dance_idx"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1796 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1797 | /** @brief Serializes the routine index. @return JSON object containing `dance_idx`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1798 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1799 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1800 | json["dance_idx"] = dance_idx_; | Statement / continuation | Contributes json["dance_idx"] = dance_idx_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1801 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1802 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1803 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1804 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1805 | int dance_idx_; ///&lt; Service-defined lion-dance routine index. | Statement / continuation | Contributes int dance_idx_; ///&lt; Service-defined lion-dance routine index. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1806 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1807 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1808 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1809 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1810 | } // namespace booster::robot::b1 | Statement / continuation | Contributes } // namespace booster::robot::b1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1811 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1812 | #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ | Preprocessor directive | Applies #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_API_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-9bc48718c28e98"></a>

#### 10.751 Booster_T2/docs/section05/b1_loco_client.txt

- Package and format — · text · mode depends on caller. 1026 lines.
- Role b1 loco client — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__
    3  
    4  #include <memory>
    5  
    6  #include <booster/robot/rpc/rpc_client.hpp>
    7  #include "b1_loco_api.hpp"
    8  
    9  namespace booster {
   10  namespace robot {
   11  namespace b1 {
   12  
   13  /**
   14   * @file b1_loco_client.hpp
   15   * @brief Synchronous and fire-and-forget client APIs for B1 locomotion.
   16   */
   17  
   18  /**
   19   * @brief Client for the robot locomotion RPC service.
   20   *
   21   * Call Init() before any request method. Most operations wait for a service
   22   * response and return an RPC status code; MoveCommand() is the main
   23   * fire-and-forget convenience method. Query methods parse JSON response bodies
   24   * into the supplied output objects and may throw nlohmann::json::exception if
   25   * a successful response contains malformed data.
   26   *
   27   * @note Supported model: K1 | T1 | T2
   28   * @note Model restrictions are repeated on the affected methods and summarized
   29   * by LocoApiId in b1_loco_api.hpp.
   30   *
   31   * @note This class does not initialize ChannelFactory. Applications must
   32   * initialize the channel transport before calling Init().
   33   * @see LocoApiId
   34   * @see kRpcStatusCodeSuccess
   35   */
   36  class B1LocoClient {
   37  public:
   38      /** @brief Constructs an uninitialized locomotion client. */
   39      B1LocoClient() = default;
   40  
   41      /** @brief Destroys the client and its RPC transport handle. */
   42      ~B1LocoClient() = default;
   43  
   44      /**
   45       * @brief Initializes the client for the default robot.
   46       *
   47       * The RPC channel is `rt/LocoApiTopic`.
   48       */
   49      void Init();
   50  
   51      /**
   52       * @brief Initializes the client for a named robot.
   53       *
   54       * @param robot_name Robot-name suffix. An empty string selects the default
   55       * robot; otherwise the RPC channel is `rt/LocoApiTopic/<robot_name>`.
   56       */
   57      void Init(const std::string &robot_name);
   58  
   59      /**
   60       * @brief Waits for the locomotion RPC service to become available.
   61       *
   62       * @param timeout_ms Maximum wait duration in milliseconds.
   63       * @param require_response_path `true` to require both request and response
   64       * endpoints; `false` to require only the request endpoint.
   65       * @return `true` when the requested endpoints are available before the
   66       * timeout; otherwise `false`. Also returns `false` before Init().
   67       */
   68      bool WaitForService(
   69          int64_t timeout_ms = booster::robot::RpcClient::kDefaultWaitForServiceTimeoutMs,
   70          bool require_response_path = true);
   71  
   72      /**
   73       * @brief Sends a request and waits up to the default one-second timeout.
   74       *
   75       * @param api_id Operation identifier.
   76       * @param param Serialized JSON request body, or an empty string for an
   77       * operation without a payload.
   78       * @return RPC response status; kRpcStatusCodeSuccess on success.
   79       * @pre Init() has been called.
   80       */
   81      int32_t SendApiRequest(LocoApiId api_id, const std::string &param);
   82  
   83      /**
   84       * @brief Sends a request and waits for a response with a custom timeout.
   85       *
   86       * @param api_id Operation identifier.
   87       * @param param Serialized JSON request body.
   88       * @param timeout_ms Response timeout in milliseconds.
   89       * @return RPC response status; kRpcStatusCodeSuccess on success.
   90       * @pre Init() has been called.
   91       */
   92      int32_t SendApiRequest(LocoApiId api_id, const std::string &param, int64_t timeout_ms);
   93  
   94      /**
   95       * @brief Sends a request without waiting for service execution to finish.
   96       *
   97       * @param api_id Operation identifier.
   98       * @param param Serialized JSON request body.
   99       * @return Transport submission status. Success confirms submission, not
  100       * execution by the robot.
  101       * @pre Init() has been called.
  102       */
  103      int32_t SendApiRequestFireAndForget(LocoApiId api_id, const std::string &param);
  104  
  105      /**
  106       * @brief Sends a request and returns the complete RPC response.
  107       *
  108       * @param api_id Operation identifier.
  109       * @param param Serialized JSON request body.
  110       * @param[out] resp Complete response header and body, including error
  111       * responses.
  112       * @return RPC response status; kRpcStatusCodeSuccess on success.
  113       * @pre Init() has been called.
  114       */
  115      int32_t SendApiRequestWithResponse(LocoApiId api_id, const std::string &param, Response &resp);
  116  
  117      /**
  118       * @brief Change robot mode
  119       * @note Supported model: K1 | T1 | T2
  120       * @note RobotMode::kSoccer supported model: K1 | T1
  121       *
  122       * @param mode robot mode, see RobotMode enum for available mode definitions
  123       *
  124       * @return 0 if success, otherwise return error code
  125       * @see @ref b1_loco_model_support_matrix
  126       */
  127      int32_t ChangeMode(RobotMode mode) {
  128          ChangeModeParameter change_mode(mode);
  129          std::string param = change_mode.ToJson().dump();
  130          return SendApiRequest(LocoApiId::kChangeMode, param);
  131      }
  132  
  133      /**
  134       * @brief Get current robot mode
  135       *
  136       * @param[out] get_mode_response Reference to store the response data, including:
  137       * - mode (RobotMode enum value)
  138       *
  139       * @return 0 if success, otherwise return error code
  140       * @see ChangeMode() for mode switching API
  141       * @see RobotMode enum for available mode definitions
  142       */
  143      int32_t GetMode(GetModeResponse &get_mode_response) {
  144          std::string param{};
  145          Response resp;
  146          int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetMode,
  147                                                   param, resp);
  148          if (ret != 0) {
  149              return ret;
  150          }
  151          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  152          get_mode_response.FromJson(body_json);
  153          return ret;
  154      }
  155  
  156      /**
  157       * @brief Get current robot status
  158       *
  159       * @param[out] get_status_response Reference to store the response data, including:
  160       * - current_mode (RobotMode enum value)
  161       * - current_body_control (BodyControl enum value)
  162       * - current_actions (vector of Action enum values)
  163       *
  164       * @return 0 if success, otherwise return error code
  165       */
  166      int32_t GetStatus(GetStatusResponse &get_status_response) {
  167          std::string param{};
  168          Response resp;
  169          int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetStatus,
  170                                                   param, resp);
  171          if (ret != 0) {
  172              return ret;
  173          }
  174          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  175          get_status_response.FromJson(body_json);
  176          return ret;
  177      }
  178  
  179      /**
  180       * @brief Get robot info
  181       *
  182       * @param[out] get_robot_info_response Reference to store the response data, including:
  183       * - name (std::string)
  184       * - nickname (std::string)
  185       * - version (std::string)
  186       * - model (std::string)
  187       * - serial_number (std::string)
  188       * - edition (std::string)
  189       * - region (std::string)
  190       *
  191       * @return 0 if success, otherwise return error code
  192       */
  193      int32_t GetRobotInfo(GetRobotInfoResponse &get_robot_info_response) {
  194          std::string param{};
  195          Response resp;
  196          int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetRobotInfo,
  197                                                   param, resp);
  198          if (ret != 0) {
  199              return ret;
  200          }
  201          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  202          get_robot_info_response.FromJson(body_json);
  203          return ret;
  204      }
  205  
  206      /**
  207       * @brief Query IMU devices (static catalog from robot_config). RPC JSON uses field "imus".
  208       * @param[out] info kind_ is kSensors; json_ holds RPC body. Use booster::robot::ImuInfoListFromDeviceInfo(list, info)
  209       * (see device_info_parser.hpp).
  210       * @return 0 if success, otherwise error code
  211       */
  212      int32_t GetSensors(DeviceInfo &info) {
  213          std::string param{};
  214          Response resp;
  215          int32_t ret =
  216              SendApiRequestWithResponse(LocoApiId::kGetSensors, param, resp);
  217          if (ret != 0) {
  218              return ret;
  219          }
  220          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  221          info.FromJson(body_json);
  222          info.kind_ = DeviceInfoKind::kSensors;
  223          return ret;
  224      }
  225  
  226      /**
  227       * @brief Query hand end-effector catalog from robot_config (static). RPC JSON uses field
  228       * "hands"; use booster::robot::HandListFromDeviceInfo(list, info) (see device_info_parser.hpp).
  229       *
  230       * @param[out] info kind_ is kHands; json_ holds RPC body (field "hands").
  231       * @return 0 if success, otherwise error code
  232       */
  233      int32_t GetHands(DeviceInfo &info) {
  234          std::string param{};
  235          Response resp;
  236          int32_t ret =
  237              SendApiRequestWithResponse(LocoApiId::kGetHands, param, resp);
  238          if (ret != 0) {
  239              return ret;
  240          }
  241          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  242          info.FromJson(body_json);
  243          info.kind_ = DeviceInfoKind::kHands;
  244          return ret;
  245      }
  246  
  247      /**
  248       * @brief Query static robot model (URDF-derived via RBDL on the motion stack).
  249       * RPC JSON nests model under "robot_model". Use booster::robot::RobotModelFromDeviceInfo(model, info)
  250       * (see device_info_parser.hpp).
  251       *
  252       * @param[out] info kind_ is kRobotModel; json_ holds RPC body (key "robot_model").
  253       * @return 0 if success, otherwise error code
  254       */
  255      int32_t GetRobotModel(DeviceInfo &info) {
  256          std::string param{};
  257          Response resp;
  258          int32_t ret =
  259              SendApiRequestWithResponse(LocoApiId::kGetRobotModel, param, resp);
  260          if (ret != 0) {
  261              return ret;
  262          }
  263          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  264          info.FromJson(body_json);
  265          info.kind_ = DeviceInfoKind::kRobotModel;
  266          return ret;
  267      }
  268  
  269      /**
  270       * @brief Move robot
  271       *
  272       * @param vx linear velocity in x direction, unit: m/s
  273       * @param vy linear velocity in y direction, unit: m/s
  274       * @param vyaw angular velocity, unit: rad/s
  275       *
  276       * @return 0 if success, otherwise return error code
  277       * @note The service clamps the requested velocity using limits from the
  278       * active robot mode and model configuration.
  279       */
  280      int32_t Move(float vx, float vy, float vyaw) {
  281          MoveParameter move(vx, vy, vyaw);
  282          std::string param = move.ToJson().dump();
  283          return SendApiRequest(LocoApiId::kMove, param);
  284      }
  285  
  286      /**
  287       * @brief Send robot movement command without waiting for response
  288       *
  289       * @param vx linear velocity in x direction, unit: m/s
  290       * @param vy linear velocity in y direction, unit: m/s
  291       * @param vyaw angular velocity, unit: rad/s
  292       *
  293       * @return 0 if success, otherwise return error code
  294       * @note This method confirms transport submission only and is intended for
  295       * periodic velocity streaming.
  296       */
  297      int32_t MoveCommand(float vx, float vy, float vyaw) {
  298          MoveParameter move(vx, vy, vyaw);
  299          std::string param = move.ToJson().dump();
  300          return SendApiRequestFireAndForget(LocoApiId::kMove, param);
  301      }
  302  
  303      /**
  304       * @brief Robot rotates its head
  305       *
  306       * @param pitch pitch angle, unit: rad
  307       * @param yaw yaw angle, unit: rad
  308       *
  309       * @return 0 if success, otherwise return error code
  310       */
  311      int32_t RotateHead(float pitch, float yaw) {
  312          RotateHeadParameter head_ctrl(pitch, yaw);
  313          std::string param = head_ctrl.ToJson().dump();
  314          return SendApiRequest(LocoApiId::kRotateHead, param);
  315      }
  316  
  317      /**
  318       * @brief Robot rotates its head to target position within specific time
  319       *
  320       * @param pitch target pitch angle, unit: rad
  321       * @param yaw target yaw angle, unit: rad
  322       * @param time_millis duration to reach the target, unit: ms
  323       *
  324       * @return 0 if success, otherwise return error code
  325       */
  326      int32_t RotateHeadWithTime(float pitch, float yaw, int time_millis) {
  327          RotateHeadWithTimeParameter head_ctrl(pitch, yaw, time_millis);
  328          std::string param = head_ctrl.ToJson().dump();
  329          return SendApiRequest(LocoApiId::kRotateHeadWithTime, param);
  330      }
  331  
  332      /**
  333       * @brief Robot waves its hand
  334       * @note Supported model: K1 | T1 | T2
  335       * @note Start and stop supported model: K1 | T1
  336       * @note T2 supports start only and refuses kHandClose because its trajectory
  337       * completes automatically. The current T1_7DofArm factory configuration returns
  338       * kRpcStatusCodeServerRefused for both requests.
  339       *
  340       * @param action kHandOpen to start or kHandClose to stop.
  341       *
  342       * @return 0 if success, otherwise return error code
  343       * @see @ref b1_loco_model_support_matrix
  344       */
  345      int32_t WaveHand(HandAction action) {
  346          WaveHandParameter wave_hand(kRightHand, action);
  347          std::string param = wave_hand.ToJson().dump();
  348          return SendApiRequest(LocoApiId::kWaveHand, param);
  349      }
  350  
  351      /**
  352       * @brief Rotates the head continuously in the requested joint directions.
  353       *
  354       * @param pitch_direction Pitch-joint direction: `-1`, `0`, or `1` for
  355       * negative, stopped, or positive motion.
  356       * @param yaw_direction Yaw-joint direction: `-1`, `0`, or `1` for
  357       * negative, stopped, or positive motion.
  358       *
  359       * @return 0 if success, otherwise return error code
  360       * @note The service clamps motion at the configured head joint limits.
  361       */
  362      int32_t RotateHeadWithDirection(int pitch_direction, int yaw_direction) {
  363          RotateHeadWithDirectionParameter head_ctrl(pitch_direction, yaw_direction);
  364          std::string param = head_ctrl.ToJson().dump();
  365          return SendApiRequest(LocoApiId::kRotateHeadWithDirection, param);
  366      }
  367  
  368      /**
  369       * @brief Requests the model-configured lie-down trajectory.
  370       * @warning This API is unstable and may change in future releases.
  371       * @warning On the current K1 configuration, the service accepts this call
  372       * and dispatches a model-configured nested trajectory, but all currently
  373       * configured K1 nested-trajectory slots are placeholders. The call may
  374       * return success while commanding a zero-position trajectory instead of a
  375       * supported lie-down motion.
  376       * @return 0 if success, otherwise return error code
  377       * @note Standard T1 provides the intended lie-down trajectory and T2 uses
  378       * its model-specific trajectory. The current T1_7DofArm factory
  379       * configuration returns kRpcStatusCodeServerRefused.
  380       * @see @ref b1_loco_model_support_matrix
  381       */
  382      int32_t LieDown() {
  383          return SendApiRequest(LocoApiId::kLieDown, "");
  384      }
  385  
  386      /**
  387       * @brief The robot gets up
  388       * @note Supported model: K1 | T1 | T2
  389       * @note GetUpVersion::kV2 supported model: K1
  390       * @note T1_7DofArm disables hand actions and returns
  391       * kRpcStatusCodeServerRefused before version dispatch.
  392       *
  393       * @param version get-up behavior version, options are: kV1, kV2
  394       *
  395       * @return 0 if success, otherwise return error code
  396       */
  397      int32_t GetUp(GetUpVersion version = GetUpVersion::kV1) {
  398          GetUpParameter param(version);
  399          std::string json = param.ToJson().dump();
  400          return SendApiRequest(LocoApiId::kGetUp, json);
  401      }
  402  
  403      /**
  404       * @brief The robot gets up to specified mode, either kWalking or kSoccer
  405       * @note Supported model: K1 | T1 | T2
  406       * @note GetUpVersion::kV2 supported model: K1
  407       * @note T2 supports kV1 with walking mode, but soccer mode is disabled on
  408       * T2. T1_7DofArm returns
  409       * kRpcStatusCodeServerRefused because hand actions are disabled.
  410       *
  411       * @param mode target mode after getting up, options are: kWalking, kSoccer
  412       * @param version get-up behavior version, options are: kV1, kV2
  413       *
  414       * @return 0 if success, otherwise return error code
  415       * @see @ref b1_loco_model_support_matrix
  416       */
  417      int32_t GetUpWithMode(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) {
  418          GetUpWithModeParameter param(mode, version);
  419          std::string json = param.ToJson().dump();
  420          return SendApiRequest(LocoApiId::kGetUpWithMode, json);
  421      }
  422  
  423      /**
  424       * @brief The robot executes a powerful kicking motion.
  425       *
  426       * @return 0 if success, otherwise return error code
  427       * @note The RPC handler has no model-name gate. T1 provides the intended
  428       * shooting motion; a robot without a valid transition to that motion returns
  429       * kRpcStatusCodeStateTransitionFailed.
  430       * @see @ref b1_loco_model_support_matrix
  431       */
  432      int32_t Shoot() {
  433          return SendApiRequest(LocoApiId::kShoot, "");
  434      }
  435  
  436      /**
  437       * @brief Move hand end-effector to a target posture(position & orientation) with an auxiliary point
  438       * @note Supported model: K1 | T1
  439       * @note The handler has no model-name gate; if the configured planner
  440       * cannot be started or updated, the service returns
  441       * kRpcStatusCodeStateTransitionFailed.
  442       *
  443       * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach.
  444       * It contains position & orientation.
  445       * @param aux_posture Represents the auxiliary point on the end-effector's motion arc trajectory
  446       * @param time_millis Specifies the duration, in milliseconds, for completing the movement.
  447       * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand).
  448       *
  449       * @return 0 if success, otherwise return error code
  450       * @see @ref b1_loco_model_support_matrix
  451       */
  452      int32_t MoveHandEndEffectorWithAux(const Posture &target_posture, const Posture &aux_posture, int time_millis, HandIndex hand_index) {
  453          MoveHandEndEffectorParameter move_hand(target_posture, aux_posture, time_millis, hand_index);
  454          std::string param = move_hand.ToJson().dump();
  455          return SendApiRequest(LocoApiId::kMoveHandEndEffector, param);
  456      }
  457  
  458      /**
  459       * @brief Move hand end-effector with a target posture(position & orientation)
  460       * @note Supported model: K1 | T1
  461       * @note The handler has no model-name gate; if the configured planner
  462       * cannot be started or updated, the service returns
  463       * kRpcStatusCodeStateTransitionFailed.
  464       * @deprecated This API will be removed in a future version. Use
  465       * MoveHandEndEffectorV2() instead.
  466       * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach.
  467       * It contains position & orientation.
  468       * @param time_millis Specifies the duration, in milliseconds, for completing the movement.
  469       * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand).
  470       *
  471       * @return 0 if success, otherwise return error code
  472       *
  473       * @details
  474       * **Reason for deprecation**: This API is deprecated due to an implicit rotational offset (rot) being applied to the target orientation.
  475       * The final orientation is calculated as orientation = rot * offset, which contradicts the parameter description of `target_posture`.
  476       * @see @ref b1_loco_model_support_matrix
  477       */
  478      int32_t MoveHandEndEffector(const Posture &target_posture, int time_millis, HandIndex hand_index) {
  479          MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, false);
  480          std::string param = move_hand.ToJson().dump();
  481          return SendApiRequest(LocoApiId::kMoveHandEndEffector, param);
  482      }
  483  
  484      /**
  485       * @brief Move hand end-effector with a target posture(position & orientation)
  486       * @note Supported model: K1 | T1
  487       * @note The handler has no model-name gate; if the configured planner
  488       * cannot be started or updated, the service returns
  489       * kRpcStatusCodeStateTransitionFailed.
  490       *
  491       * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach.
  492       * It contains position & orientation.
  493       * @param time_millis Specifies the duration, in milliseconds, for completing the movement.
  494       * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand).
  495       *
  496       * @return 0 if success, otherwise return error code
  497       * @see @ref b1_loco_model_support_matrix
  498       */
  499      int32_t MoveHandEndEffectorV2(const Posture &target_posture, int time_millis, HandIndex hand_index) {
  500          MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, true);
  501          std::string param = move_hand.ToJson().dump();
  502          return SendApiRequest(LocoApiId::kMoveHandEndEffector, param);
  503      }
  504  
  505      /**
  506       * @brief Move dual hand end-effector to target postures(position & orientation)
  507       * @note Supported model: K1 | T1
  508       * @note The handler has no model-name gate; if the configured planner
  509       * cannot be started or updated, the service returns
  510       * kRpcStatusCodeStateTransitionFailed.
  511       *
  512       * @param left_target_posture Represents the target posture in base frame (torso frame) that the left hand end-effector should reach.
  513       * It contains position & orientation.
  514       * @param right_target_posture Represents the target posture in base frame (torso frame) that the right hand end-effector should reach.
  515       * It contains position & orientation.
  516       * @param time_millis Specifies the duration, in milliseconds, for completing the movement.
  517       *
  518       * @return 0 if success, otherwise return error code
  519       * @see @ref b1_loco_model_support_matrix
  520       */
  521      int32_t MoveDualHandEndEffector(
  522          const Posture &left_target_posture,
  523          const Posture &right_target_posture,
  524          int time_millis) {
  525          MoveDualHandEndEffectorParameter move_dual_hand(
  526              left_target_posture,
  527              right_target_posture,
  528              time_millis);
  529          std::string param = move_dual_hand.ToJson().dump();
  530          return SendApiRequest(LocoApiId::kMoveDualHandEndEffector, param);
  531      }
  532  
  533      /**
  534       * @brief Stop hand end-effector movement
  535       * @note Supported model: K1 | T1
  536       * @note The handler has no model-name gate. If the planner action is not
  537       * active, the service returns kRpcStatusCodeBadRequest.
  538       *
  539       * @return 0 if success, otherwise return error code
  540       * @see @ref b1_loco_model_support_matrix
  541       */
  542      int32_t StopHandEndEffector() {
  543          return SendApiRequest(LocoApiId::kStopHandEndEffector, "");
  544      }
  545  
  546      /**
  547       * @brief Control gripper
  548       * @note Supported model: K1 | T1 | T2
  549       * @note Requires a compatible gripper. Commands are refused in damping
  550       * mode.
  551       *
  552       * @param motion_param motion parameter, include position, force, velocity, see `GripperMotionParameter`
  553       * @param mode gripper control mode, options are: kPosition, kForce, see `GripperControlMode`
  554       * @param hand_index hand index, options are: kLeftHand, kRightHand
  555       *
  556       * @return 0 if success, otherwise return error code
  557       */
  558      int32_t ControlGripper(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) {
  559          ControlGripperParameter control_gripper(motion_param, mode, hand_index);
  560          std::string param = control_gripper.ToJson().dump();
  561          return SendApiRequest(LocoApiId::kControlGripper, param);
  562      }
  563  
  564      /**
  565       * @brief Get frame transform
  566       *
  567       * @param src Source frame.
  568       * @param dst Destination frame.
  569       * @param[out] transform Calculated transform from `src` to `dst`.
  570       *
  571       * @return 0 if success, otherwise return error code
  572       */
  573      int32_t GetFrameTransform(Frame src, Frame dst, Transform &transform) {
  574          GetFrameTransformParameter frame_transform(src, dst);
  575          std::string param = frame_transform.ToJson().dump();
  576          Response resp;
  577          int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetFrameTransform, param, resp);
  578          if (ret != 0) {
  579              return ret;
  580          }
  581          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  582          transform.FromJson(body_json);
  583          return 0;
  584      }
  585  
  586      /**
  587       * @brief Switches hand end-effector control mode on the legacy service backend.
  588       *
  589       * @param switch_on true to switch on, false to switch off
  590       *
  591       * @return 0 if success, otherwise return error code
  592       * @deprecated The robot-state-manager RPC handler does not implement this ID
  593       * and returns kRpcStatusCodeBadRequest. The legacy LocoApiService handler
  594       * does implement it. Do not rely on this method unless the active server
  595       * backend is known.
  596       */
  597      int32_t SwitchHandEndEffectorControlMode(bool switch_on) {
  598          SwitchHandEndEffectorControlModeParameter switch_param(switch_on);
  599          std::string param = switch_param.ToJson().dump();
  600          return SendApiRequest(LocoApiId::kSwitchHandEndEffectorControlMode, param);
  601      }
  602  
  603      /**
  604       * @brief Handshake
  605       *
  606       * @param action whether to start handshake action, options are: kHandOpen, kHandClose
  607       *
  608       * @return 0 if success, otherwise return error code
  609       * @note The RPC handler has no model-name gate. A factory configuration
  610       * with this action disabled, including the current T1_7DofArm
  611       * configuration, returns kRpcStatusCodeServerRefused. An unavailable
  612       * action transition returns kRpcStatusCodeStateTransitionFailed.
  613       * @see @ref b1_loco_model_support_matrix
  614       */
  615      int32_t Handshake(HandAction action) {
  616          HandshakeParameter handshake(action);
  617          std::string param = handshake.ToJson().dump();
  618          return SendApiRequest(LocoApiId::kHandshake, param);
  619      }
  620  
  621      /**
  622       * @brief Make the robot perform a hand-on-chest greeting
  623       * @note Supported model: T2
  624       * @note A lower request is accepted only while the raised greeting
  625       * trajectory is active.
  626       *
  627       * @param up true to raise the hand to the chest, false to lower it
  628       *
  629       * @return 0 if success, otherwise return error code
  630       * @see @ref b1_loco_model_support_matrix
  631       */
  632      int32_t HandOnChestGreeting(bool up) {
  633          HandOnChestGreetingParameter greeting_param(up);
  634          std::string param = greeting_param.ToJson().dump();
  635          return SendApiRequest(LocoApiId::kHandOnChestGreeting, param);
  636      }
  637  
  638      /**
  639       * @brief Control dexterous hand
  640       * @note Supported model: K1 | T1 | T2
  641       * @note Requires a compatible dexterous hand. Commands are refused in
  642       * damping mode.
  643       *
  644       * @param finger_params finger parameters, include position, force, speed, see `DexterousFingerParameter`
  645       * @param hand_index hand index, options are: kLeftHand, kRightHand
  646       * @param hand_type hand type, options are: kInspireHand, kInspireTouchHand, kRevoHand
  647       *
  648       * @return 0 if success, otherwise return error code
  649       */
  650      int32_t ControlDexterousHand(const std::vector<DexterousFingerParameter> &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHandType::kInspireHand) {
  651          ControlDexterousHandParameter control_dexterous_hand(finger_params, hand_index, hand_type);
  652          std::string param = control_dexterous_hand.ToJson().dump();
  653          return SendApiRequest(LocoApiId::kControlDexterousHand, param);
  654      }
  655  
  656      /**
  657       * @brief Make the robot perform a dance.
  658       * @note Supported model: K1 | T1
  659       * @note A disabled shared action capability returns
  660       * kRpcStatusCodeServerRefused; if the configured planner cannot be started
  661       * or updated, the service returns kRpcStatusCodeStateTransitionFailed.
  662       *
  663       * @param dance_id The identifier of the dance to be performed
  664       *
  665       * @return 0 if success, otherwise return error code
  666       * @see @ref b1_loco_model_support_matrix
  667       */
  668      int32_t Dance(DanceId dance_id) {
  669          DanceParameter dance(dance_id);
  670          std::string param = dance.ToJson().dump();
  671          return SendApiRequest(LocoApiId::kDance, param);
  672      }
  673  
  674      /**
  675       * @brief Plays an audio file through the robot sound service.
  676       * @note Supported model: K1 | T1 | T2
  677       * @note Requires the sound service and output hardware.
  678       *
  679       * @param sound_file_path Non-empty path accessible to the robot service.
  680       *
  681       * @return 0 if success, otherwise return error code
  682       */
  683      int32_t PlaySound(const std::string &sound_file_path) {
  684          PlaySoundParameter play_sound(sound_file_path);
  685          std::string param = play_sound.ToJson().dump();
  686          return SendApiRequest(LocoApiId::kPlaySound, param);
  687      }
  688  
  689      /**
  690       * @brief Stop sound
  691       *
  692       * @return 0 if success, otherwise return error code
  693       */
  694      int32_t StopSound() {
  695          return SendApiRequest(LocoApiId::kStopSound, "");
  696      }
  697  
  698      /**
  699       * @brief Enable or disable zero torque drag, depending on active state
  700       * @note Supported model: K1 | T1
  701       * @note The handler has no model-name gate; if the configured planner
  702       * cannot be started or updated, the service returns
  703       * kRpcStatusCodeStateTransitionFailed.
  704       *
  705       * @param active true to enable, false to disable
  706       *
  707       * @return 0 if success, otherwise return error code
  708       * @see @ref b1_loco_model_support_matrix
  709       */
  710      int32_t ZeroTorqueDrag(bool active) {
  711          ZeroTorqueDragParameter zero_torque_drag(active);
  712          std::string param = zero_torque_drag.ToJson().dump();
  713          return SendApiRequest(LocoApiId::kZeroTorqueDrag, param);
  714      }
  715  
  716      /**
  717       * @brief Start or stop recording trajectory, depending on active state
  718       * @note Supported model: K1 | T1
  719       * @note The handler has no model-name gate; if the configured planner
  720       * cannot be started or updated, the service returns
  721       * kRpcStatusCodeStateTransitionFailed.
  722       *
  723       * @param active true to start recording, false to stop
  724       *
  725       * @return 0 if success, otherwise return error code
  726       * @see @ref b1_loco_model_support_matrix
  727       */
  728      int32_t RecordTrajectory(bool active) {
  729          RecordTrajectoryParameter record_trajectory(active);
  730          std::string param = record_trajectory.ToJson().dump();
  731          return SendApiRequest(LocoApiId::kRecordTrajectory, param);
  732      }
  733  
  734      /**
  735       * @brief Replay trajectory
  736       * @note Supported model: K1 | T1
  737       * @note The handler has no model-name gate; if the configured planner
  738       * cannot be started or updated, the service returns
  739       * kRpcStatusCodeStateTransitionFailed.
  740       *
  741       * @param path Trajectory file path accessible to the robot service.
  742       *
  743       * @return 0 if success, otherwise return error code
  744       * @see @ref b1_loco_model_support_matrix
  745       */
  746      int32_t ReplayTrajectory(std::string path) {
  747          ReplayTrajectoryParameter replay_trajectory(path);
  748          std::string param = replay_trajectory.ToJson().dump();
  749          return SendApiRequest(LocoApiId::kReplayTrajectory, param);
  750      }
  751  
  752      /**
  753       * @brief Make the robot perform a whole body dance.
  754       * @note Supported model: K1 | T2
  755       * @note Values through WholeBodyDanceId::kMichaelDance1And2 supported model: K1
  756       * @note WholeBodyDanceId::kBowAndArrow and kCharlestonDance supported model: T2
  757       *
  758       * @param dance_id The identifier of the whole body dance to be performed
  759       *
  760       * @return 0 if success, otherwise return error code
  761       * @see @ref b1_loco_model_support_matrix
  762       */
  763      int32_t WholeBodyDance(WholeBodyDanceId dance_id) {
  764          WholeBodyDanceParameter dance_param(dance_id);
  765          std::string param = dance_param.ToJson().dump();
  766          return SendApiRequest(LocoApiId::kWholeBodyDance, param);
  767      }
  768  
  769      /**
  770       * @brief Make the UpperBodyCustomControl action start or stop.
  771       * @note Supported model: K1 | T1 | T2
  772       * @note Low-level commands must use the matching model-specific joint
  773       * layout from b1_api_const.hpp.
  774       *
  775       * @param start true to start the action, false to stop it
  776       *
  777       * @return 0 if success, otherwise return error code
  778       * @see @ref b1_loco_model_support_matrix
  779       */
  780      int32_t UpperBodyCustomControl(bool start) {
  781          UpperBodyCustomControlParameter upper_body_param(start);
  782          std::string param = upper_body_param.ToJson().dump();
  783          return SendApiRequest(LocoApiId::kUpperBodyCustomControl, param);
  784      }
  785  
  786      /**
  787       * @brief Reset the robot's odometry
  788       * @return 0 if success, otherwise return error code
  789       */
  790      int32_t ResetOdometry() {
  791          return SendApiRequest(LocoApiId::kResetOdometry, "");
  792      }
  793  
  794      /**
  795       * @brief Loads a custom trained trajectory and its model configuration.
  796       * @note Supported model: K1 | T2
  797       *
  798       * @param traj Trajectory file, model file, gains, scales, and joint-order
  799       * configuration.
  800       * @param[out] tid Service-assigned trajectory identifier used by activate
  801       * and unload operations.
  802       *
  803       * @return 0 if success, otherwise return error code
  804       * @see @ref b1_loco_model_support_matrix
  805       */
  806      int32_t LoadCustomTrainedTraj(const CustomTrainedTraj &traj, std::string &tid) {
  807          std::string param = traj.ToJson().dump();
  808          Response resp;
  809          int32_t ret = SendApiRequestWithResponse(LocoApiId::kLoadCustomTrainedTraj, param, resp);
  810          if (ret != 0) {
  811              return ret;
  812          }
  813  
  814          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  815          LoadCustomTrainedTrajResponse load_resp;
  816          load_resp.FromJson(body_json);
  817          tid = load_resp.tid_;
  818  
  819          return 0;
  820      }
  821  
  822      /**
  823       * @brief Activate a loaded custom trained trajectory
  824       * @note Supported model: K1 | T2
  825       *
  826       * @param tid The trajectory ID to activate
  827       *
  828       * @return 0 if success, otherwise return error code
  829       * @see @ref b1_loco_model_support_matrix
  830       */
  831      int32_t ActivateCustomTrainedTraj(const std::string &tid) {
  832          CustomTrainedTrajParameter param_obj(tid);
  833          std::string param = param_obj.ToJson().dump();
  834          return SendApiRequest(LocoApiId::kActivateCustomTrainedTraj, param);
  835      }
  836  
  837      /**
  838       * @brief Unload a custom trained trajectory
  839       * @note Supported model: K1 | T2
  840       *
  841       * @param tid The trajectory ID to unload
  842       *
  843       * @return 0 if success, otherwise return error code
  844       * @see @ref b1_loco_model_support_matrix
  845       */
  846      int32_t UnloadCustomTrainedTraj(const std::string &tid) {
  847          CustomTrainedTrajParameter param_obj(tid);
  848          std::string param = param_obj.ToJson().dump();
  849          return SendApiRequest(LocoApiId::kUnloadCustomTrainedTraj, param);
  850      }
  851  
  852      /**
  853       * @brief Get trained trajectory runtime status (custom or built-in)
  854       * @note Supported model: K1 | T1 | T2
  855       * @note T1 does not execute the trained-trajectory body controller and
  856       * normally reports idle.
  857       *
  858       * @param[out] response status / traj_id
  859       *
  860       * @return 0 if success, otherwise return error code
  861       */
  862      int32_t GetTrainedTrajStatus(GetTrainedTrajStatusResponse &response) {
  863          std::string param{};
  864          Response resp;
  865          int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetTrainedTrajStatus,
  866                                                   param, resp);
  867          if (ret != 0) {
  868              return ret;
  869          }
  870          nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  871          response.FromJson(body_json);
  872          return ret;
  873      }
  874  
  875      /**
  876       * @brief Enter wbc gait
  877       *
  878       * @return 0 if success, otherwise return error code
  879       * @note No model-name gate is applied. If the configured WBC gait cannot be
  880       * entered, the service returns kRpcStatusCodeStateTransitionFailed. Current
  881       * K1 factory software provides this path.
  882       * @see @ref b1_loco_model_support_matrix
  883       */
  884      int32_t EnterWBCGait() {
  885          return SendApiRequest(LocoApiId::kEnterWBCGait, "");
  886      }
  887  
  888      /**
  889       * @brief Exit WBC Gait
  890       *
  891       * @return 0 if success, otherwise return error code
  892       * @note No model-name gate is applied. If the configured humanlike gait
  893       * cannot be entered, the service returns
  894       * kRpcStatusCodeStateTransitionFailed.
  895       * @see @ref b1_loco_model_support_matrix
  896       */
  897      int32_t ExitWBCGait() {
  898          return SendApiRequest(LocoApiId::kExitWBCGait, "");
  899      }
  900  
  901      /**
  902       * @brief Start or stop visual side-foot kick
  903       *
  904       * @param start true to start visual kick, false to stop
  905       * @param version visual kick version, options are: kV1, kV2
  906       *
  907       * @return 0 if success, otherwise return error code
  908       * @note Neither version is rejected by model name. kV1 requests the base
  909       * visual-kick path. kV2 uses the WBC path where enabled by the factory
  910       * software and otherwise falls back to the configured non-WBC path. T1/T2
  911       * may therefore accept the request, but missing or unreachable motions return
  912       * kRpcStatusCodeStateTransitionFailed.
  913       * @see @ref b1_loco_model_support_matrix
  914       */
  915      int32_t VisualKick(bool start, VisualKickVersion version = VisualKickVersion::kV1) {
  916          VisualKickParameter parameter(start, version);
  917          std::string param = parameter.ToJson().dump();
  918          return SendApiRequest(LocoApiId::kVisualKick, param);
  919      }
  920  
  921      /**
  922       * @brief Lion dance prepare
  923       *
  924       * @details State transition rules:
  925       * - Allowed entry from: Walking mode.
  926       * - Allowed transition to: LionDanceMove or LionDanceStart.
  927       *
  928       * @param start true to enter Lion Dance prepare pose, false to exit.
  929       * @return 0 if success, otherwise return error code
  930       * @note The current K1 factory software provides the required lion-dance
  931       * motion. The handler has no model-name gate; if the configured motion or
  932       * transition is unavailable, the service returns
  933       * kRpcStatusCodeStateTransitionFailed.
  934       * @note When preparation uses an asynchronous intermediate transition, a
  935       * successful response confirms that the intermediate transition was
  936       * scheduled; it does not guarantee that the final preparation pose was
  937       * entered. Failure to release the fixed-arm state returns
  938       * kRpcStatusCodeInternalServerError.
  939       * @see @ref b1_loco_model_support_matrix
  940       */
  941      int32_t LionDancePrepare(bool start) {
  942          LionDancePrepareParameter param(start);
  943          std::string json = param.ToJson().dump();
  944          return SendApiRequest(LocoApiId::kLionDancePrepare, json);
  945      }
  946  
  947      /**
  948       * @brief Lion dance start
  949       *
  950       * @details State transition rules:
  951       * - Allowed entry from: LionDancePrepare or LionDanceMove ONLY.
  952       *
  953       * @warning
  954       * STRICTLY PROHIBITED to enter from any other state. Doing so will
  955       * cause abrupt joint jumping (discontinuity) in the arm actuators,
  956       * which poses a safety risk and may damage the hardware.
  957       *
  958       * @param dance_id The specific ID of the lion dance.
  959       * @return 0 if success, otherwise return error code
  960       * @note The current K1 factory software provides the required lion-dance
  961       * motion. The handler has no model-name gate; if the configured motion or
  962       * transition is unavailable, the service returns
  963       * kRpcStatusCodeStateTransitionFailed.
  964       * @note Failure to apply the required fixed-arm state returns
  965       * kRpcStatusCodeInternalServerError before the motion is requested.
  966       * @see @ref b1_loco_model_support_matrix
  967       */
  968      int32_t LionDanceStart(int dance_id) {
  969          LionDanceStartParameter param(dance_id);
  970          std::string json = param.ToJson().dump();
  971          return SendApiRequest(LocoApiId::kLionDanceStart, json);
  972      }
  973  
  974      /**
  975       * @brief Lion dance move
  976       *
  977       * @details State transition rules:
  978       * - Allowed entry from: LionDancePrepare and Walk Gait.
  979       * - Allowed transition to: LionDanceStart.
  980       *
  981       * @param start True to start movement synchronization, false to stop.
  982       * @return 0 if success, otherwise return error code
  983       * @note The current K1 factory software provides the required lion-dance
  984       * motion. The handler has no model-name gate; if the configured motion or
  985       * transition is unavailable, the service returns
  986       * kRpcStatusCodeStateTransitionFailed.
  987       * @note Failure to change the required fixed-arm state returns
  988       * kRpcStatusCodeInternalServerError.
  989       * @see @ref b1_loco_model_support_matrix
  990       */
  991      int32_t LionDanceMove(bool start) {
  992          LionDanceMoveParameter param{start};
  993          std::string json = param.ToJson().dump();
  994          return SendApiRequest(LocoApiId::kLionDanceMove, json);
  995      }
  996  
  997      /**
  998       * @brief Switch robot gait type
  999       *
 1000       * @param gait_type gait type, options are:
 1001       * kWholeBodyHumanlikeGait, kHalfBodyHumanlikeGait, kHalfBodyHumanlikeGaitV2,
 1002       * kWholeBodyHumanlikeGaitV2
 1003       *
 1004       * @return 0 if success, otherwise return error code
 1005       * @note The server maps each GaitType to a body control without a model-name
 1006       * gate. Current graphs broadly provide kHalfBodyHumanlikeGaitV2, while the
 1007       * other values are primarily configured on K1. If the mapped body control
 1008       * cannot be selected, the service returns
 1009       * kRpcStatusCodeStateTransitionFailed.
 1010       * @see @ref b1_loco_model_support_matrix
 1011       */
 1012      int32_t SwitchGait(GaitType gait_type) {
 1013          SwitchGaitParameter param(gait_type);
 1014          std::string json = param.ToJson().dump();
 1015          return SendApiRequest(LocoApiId::kSwitchGait, json);
 1016      }
 1017  
 1018  private:
 1019      std::shared_ptr<RpcClient> rpc_client_; ///< Underlying locomotion RPC transport.
 1020  };
 1021  
 1022  }
 1023  }
 1024  } // namespace booster::robot::b1
 1025  
 1026  #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "b1_loco_api.hpp" | Preprocessor directive | Applies #include "b1_loco_api.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | namespace b1 { | Statement / continuation | Contributes namespace b1 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * @file b1_loco_client.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * @brief Synchronous and fire-and-forget client APIs for B1 locomotion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | * @brief Client for the robot locomotion RPC service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | * Call Init() before any request method. Most operations wait for a service | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * response and return an RPC status code; MoveCommand() is the main | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * fire-and-forget convenience method. Query methods parse JSON response bodies | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * into the supplied output objects and may throw nlohmann::json::exception if | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * a successful response contains malformed data. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * @note Model restrictions are repeated on the affected methods and summarized | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * by LocoApiId in b1_loco_api.hpp. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | * @note This class does not initialize ChannelFactory. Applications must | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * initialize the channel transport before calling Init(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * @see LocoApiId | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * @see kRpcStatusCodeSuccess | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | class B1LocoClient { | Statement / continuation | Contributes class B1LocoClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | /** @brief Constructs an uninitialized locomotion client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | B1LocoClient() = default; | Statement / continuation | Contributes B1LocoClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | /** @brief Destroys the client and its RPC transport handle. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | ~B1LocoClient() = default; | Statement / continuation | Contributes ~B1LocoClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | * @brief Initializes the client for the default robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | * The RPC channel is `rt/LocoApiTopic`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * @brief Initializes the client for a named robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | * @param robot_name Robot-name suffix. An empty string selects the default | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | * robot; otherwise the RPC channel is `rt/LocoApiTopic/&lt;robot_name&gt;`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | * @brief Waits for the locomotion RPC service to become available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | * @param timeout_ms Maximum wait duration in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * @param require_response_path `true` to require both request and response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | * endpoints; `false` to require only the request endpoint. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | * @return `true` when the requested endpoints are available before the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * timeout; otherwise `false`. Also returns `false` before Init(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | bool WaitForService( | Statement / continuation | Contributes bool WaitForService( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | int64_t timeout_ms = booster::robot::RpcClient::kDefaultWaitForServiceTimeoutMs, | Statement / continuation | Contributes int64_t timeout_ms = booster::robot::RpcClient::kDefaultWaitForServiceTimeoutMs, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | bool require_response_path = true); | Statement / continuation | Contributes bool require_response_path = true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | * @brief Sends a request and waits up to the default one-second timeout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | * @param api_id Operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * @param param Serialized JSON request body, or an empty string for an | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * operation without a payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | * @return RPC response status; kRpcStatusCodeSuccess on success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * @pre Init() has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | int32_t SendApiRequest(LocoApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(LocoApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * @brief Sends a request and waits for a response with a custom timeout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | * @param api_id Operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | * @param param Serialized JSON request body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | * @param timeout_ms Response timeout in milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | * @return RPC response status; kRpcStatusCodeSuccess on success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | * @pre Init() has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | int32_t SendApiRequest(LocoApiId api_id, const std::string &param, int64_t timeout_ms); | Statement / continuation | Contributes int32_t SendApiRequest(LocoApiId api_id, const std::string &param, int64_t timeout_ms); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | * @brief Sends a request without waiting for service execution to finish. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | * @param api_id Operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | * @param param Serialized JSON request body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * @return Transport submission status. Success confirms submission, not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | * execution by the robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | * @pre Init() has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | int32_t SendApiRequestFireAndForget(LocoApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequestFireAndForget(LocoApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | * @brief Sends a request and returns the complete RPC response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | * @param api_id Operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | * @param param Serialized JSON request body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | * @param[out] resp Complete response header and body, including error | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | * responses. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | * @return RPC response status; kRpcStatusCodeSuccess on success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | * @pre Init() has been called. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | int32_t SendApiRequestWithResponse(LocoApiId api_id, const std::string &param, Response &resp); | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(LocoApiId api_id, const std::string &param, Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * @brief Change robot mode | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | * @note RobotMode::kSoccer supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | * @param mode robot mode, see RobotMode enum for available mode definitions | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | int32_t ChangeMode(RobotMode mode) { | Statement / continuation | Contributes int32_t ChangeMode(RobotMode mode) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | ChangeModeParameter change_mode(mode); | Statement / continuation | Contributes ChangeModeParameter change_mode(mode); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | std::string param = change_mode.ToJson().dump(); | Configuration field | Sets std to :string param = change_mode.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | return SendApiRequest(LocoApiId::kChangeMode, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kChangeMode, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | * @brief Get current robot mode | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | * @param[out] get_mode_response Reference to store the response data, including: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * - mode (RobotMode enum value) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * @see ChangeMode() for mode switching API | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * @see RobotMode enum for available mode definitions | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | int32_t GetMode(GetModeResponse &get_mode_response) { | Statement / continuation | Contributes int32_t GetMode(GetModeResponse &get_mode_response) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetMode, | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | param, resp); | Statement / continuation | Contributes param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | get_mode_response.FromJson(body_json); | Statement / continuation | Contributes get_mode_response.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 | * @brief Get current robot status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | * @param[out] get_status_response Reference to store the response data, including: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | * - current_mode (RobotMode enum value) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | * - current_body_control (BodyControl enum value) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | * - current_actions (vector of Action enum values) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | int32_t GetStatus(GetStatusResponse &get_status_response) { | Statement / continuation | Contributes int32_t GetStatus(GetStatusResponse &get_status_response) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetStatus, | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | param, resp); | Statement / continuation | Contributes param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | get_status_response.FromJson(body_json); | Statement / continuation | Contributes get_status_response.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | * @brief Get robot info | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | * @param[out] get_robot_info_response Reference to store the response data, including: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | * - name (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | * - nickname (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | * - version (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 | * - model (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | * - serial_number (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | * - edition (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 189 | * - region (std::string) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | int32_t GetRobotInfo(GetRobotInfoResponse &get_robot_info_response) { | Statement / continuation | Contributes int32_t GetRobotInfo(GetRobotInfoResponse &get_robot_info_response) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetRobotInfo, | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetRobotInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | param, resp); | Statement / continuation | Contributes param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | get_robot_info_response.FromJson(body_json); | Statement / continuation | Contributes get_robot_info_response.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | * @brief Query IMU devices (static catalog from robot_config). RPC JSON uses field "imus". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | * @param[out] info kind_ is kSensors; json_ holds RPC body. Use booster::robot::ImuInfoListFromDeviceInfo(list, info) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | * (see device_info_parser.hpp). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | * @return 0 if success, otherwise error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 212 | int32_t GetSensors(DeviceInfo &info) { | Statement / continuation | Contributes int32_t GetSensors(DeviceInfo &info) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | int32_t ret = | Statement / continuation | Contributes int32_t ret = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | SendApiRequestWithResponse(LocoApiId::kGetSensors, param, resp); | Statement / continuation | Contributes SendApiRequestWithResponse(LocoApiId::kGetSensors, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | info.FromJson(body_json); | Statement / continuation | Contributes info.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | info.kind_ = DeviceInfoKind::kSensors; | Configuration field | Sets info.kind_ to DeviceInfoKind::kSensors;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | * @brief Query hand end-effector catalog from robot_config (static). RPC JSON uses field | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 | * "hands"; use booster::robot::HandListFromDeviceInfo(list, info) (see device_info_parser.hpp). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | * @param[out] info kind_ is kHands; json_ holds RPC body (field "hands"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 231 | * @return 0 if success, otherwise error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 232 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 233 | int32_t GetHands(DeviceInfo &info) { | Statement / continuation | Contributes int32_t GetHands(DeviceInfo &info) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | int32_t ret = | Statement / continuation | Contributes int32_t ret = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | SendApiRequestWithResponse(LocoApiId::kGetHands, param, resp); | Statement / continuation | Contributes SendApiRequestWithResponse(LocoApiId::kGetHands, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | info.FromJson(body_json); | Statement / continuation | Contributes info.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | info.kind_ = DeviceInfoKind::kHands; | Configuration field | Sets info.kind_ to DeviceInfoKind::kHands;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | * @brief Query static robot model (URDF-derived via RBDL on the motion stack). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | * RPC JSON nests model under "robot_model". Use booster::robot::RobotModelFromDeviceInfo(model, info) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | * (see device_info_parser.hpp). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | * @param[out] info kind_ is kRobotModel; json_ holds RPC body (key "robot_model"). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | * @return 0 if success, otherwise error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | int32_t GetRobotModel(DeviceInfo &info) { | Statement / continuation | Contributes int32_t GetRobotModel(DeviceInfo &info) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | int32_t ret = | Statement / continuation | Contributes int32_t ret = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | SendApiRequestWithResponse(LocoApiId::kGetRobotModel, param, resp); | Statement / continuation | Contributes SendApiRequestWithResponse(LocoApiId::kGetRobotModel, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | info.FromJson(body_json); | Statement / continuation | Contributes info.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | info.kind_ = DeviceInfoKind::kRobotModel; | Configuration field | Sets info.kind_ to DeviceInfoKind::kRobotModel;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | * @brief Move robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 271 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | * @param vx linear velocity in x direction, unit: m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | * @param vy linear velocity in y direction, unit: m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | * @param vyaw angular velocity, unit: rad/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | * @note The service clamps the requested velocity using limits from the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | * active robot mode and model configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 280 | int32_t Move(float vx, float vy, float vyaw) { | Statement / continuation | Contributes int32_t Move(float vx, float vy, float vyaw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | MoveParameter move(vx, vy, vyaw); | Statement / continuation | Contributes MoveParameter move(vx, vy, vyaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | std::string param = move.ToJson().dump(); | Configuration field | Sets std to :string param = move.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | return SendApiRequest(LocoApiId::kMove, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kMove, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 287 | * @brief Send robot movement command without waiting for response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | * @param vx linear velocity in x direction, unit: m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 290 | * @param vy linear velocity in y direction, unit: m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 291 | * @param vyaw angular velocity, unit: rad/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 292 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | * @note This method confirms transport submission only and is intended for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 295 | * periodic velocity streaming. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 297 | int32_t MoveCommand(float vx, float vy, float vyaw) { | Statement / continuation | Contributes int32_t MoveCommand(float vx, float vy, float vyaw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | MoveParameter move(vx, vy, vyaw); | Statement / continuation | Contributes MoveParameter move(vx, vy, vyaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | std::string param = move.ToJson().dump(); | Configuration field | Sets std to :string param = move.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | return SendApiRequestFireAndForget(LocoApiId::kMove, param); | Statement / continuation | Contributes return SendApiRequestFireAndForget(LocoApiId::kMove, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 304 | * @brief Robot rotates its head | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 305 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | * @param pitch pitch angle, unit: rad | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | * @param yaw yaw angle, unit: rad | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 308 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | int32_t RotateHead(float pitch, float yaw) { | Statement / continuation | Contributes int32_t RotateHead(float pitch, float yaw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | RotateHeadParameter head_ctrl(pitch, yaw); | Statement / continuation | Contributes RotateHeadParameter head_ctrl(pitch, yaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | std::string param = head_ctrl.ToJson().dump(); | Configuration field | Sets std to :string param = head_ctrl.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | return SendApiRequest(LocoApiId::kRotateHead, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kRotateHead, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 318 | * @brief Robot rotates its head to target position within specific time | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 319 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | * @param pitch target pitch angle, unit: rad | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 321 | * @param yaw target yaw angle, unit: rad | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 | * @param time_millis duration to reach the target, unit: ms | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 323 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 325 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 326 | int32_t RotateHeadWithTime(float pitch, float yaw, int time_millis) { | Statement / continuation | Contributes int32_t RotateHeadWithTime(float pitch, float yaw, int time_millis) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | RotateHeadWithTimeParameter head_ctrl(pitch, yaw, time_millis); | Statement / continuation | Contributes RotateHeadWithTimeParameter head_ctrl(pitch, yaw, time_millis); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | std::string param = head_ctrl.ToJson().dump(); | Configuration field | Sets std to :string param = head_ctrl.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | return SendApiRequest(LocoApiId::kRotateHeadWithTime, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kRotateHeadWithTime, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 | * @brief Robot waves its hand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 334 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 335 | * @note Start and stop supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | * @note T2 supports start only and refuses kHandClose because its trajectory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | * completes automatically. The current T1_7DofArm factory configuration returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 338 | * kRpcStatusCodeServerRefused for both requests. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 339 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | * @param action kHandOpen to start or kHandClose to stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 343 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 344 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 345 | int32_t WaveHand(HandAction action) { | Statement / continuation | Contributes int32_t WaveHand(HandAction action) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | WaveHandParameter wave_hand(kRightHand, action); | Statement / continuation | Contributes WaveHandParameter wave_hand(kRightHand, action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | std::string param = wave_hand.ToJson().dump(); | Configuration field | Sets std to :string param = wave_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | return SendApiRequest(LocoApiId::kWaveHand, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kWaveHand, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 352 | * @brief Rotates the head continuously in the requested joint directions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 353 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | * @param pitch_direction Pitch-joint direction: `-1`, `0`, or `1` for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 355 | * negative, stopped, or positive motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 356 | * @param yaw_direction Yaw-joint direction: `-1`, `0`, or `1` for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 357 | * negative, stopped, or positive motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 358 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 360 | * @note The service clamps motion at the configured head joint limits. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 361 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 362 | int32_t RotateHeadWithDirection(int pitch_direction, int yaw_direction) { | Statement / continuation | Contributes int32_t RotateHeadWithDirection(int pitch_direction, int yaw_direction) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | RotateHeadWithDirectionParameter head_ctrl(pitch_direction, yaw_direction); | Statement / continuation | Contributes RotateHeadWithDirectionParameter head_ctrl(pitch_direction, yaw_direction); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | std::string param = head_ctrl.ToJson().dump(); | Configuration field | Sets std to :string param = head_ctrl.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | return SendApiRequest(LocoApiId::kRotateHeadWithDirection, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kRotateHeadWithDirection, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 369 | * @brief Requests the model-configured lie-down trajectory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 370 | * @warning This API is unstable and may change in future releases. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 371 | * @warning On the current K1 configuration, the service accepts this call | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 372 | * and dispatches a model-configured nested trajectory, but all currently | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 373 | * configured K1 nested-trajectory slots are placeholders. The call may | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 | * return success while commanding a zero-position trajectory instead of a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 375 | * supported lie-down motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 376 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 377 | * @note Standard T1 provides the intended lie-down trajectory and T2 uses | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 378 | * its model-specific trajectory. The current T1_7DofArm factory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 379 | * configuration returns kRpcStatusCodeServerRefused. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 380 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 381 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 382 | int32_t LieDown() { | Statement / continuation | Contributes int32_t LieDown() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | return SendApiRequest(LocoApiId::kLieDown, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kLieDown, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 387 | * @brief The robot gets up | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 388 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 389 | * @note GetUpVersion::kV2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 390 | * @note T1_7DofArm disables hand actions and returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 391 | * kRpcStatusCodeServerRefused before version dispatch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 392 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | * @param version get-up behavior version, options are: kV1, kV2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 394 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 396 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 397 | int32_t GetUp(GetUpVersion version = GetUpVersion::kV1) { | Statement / continuation | Contributes int32_t GetUp(GetUpVersion version = GetUpVersion::kV1) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | GetUpParameter param(version); | Statement / continuation | Contributes GetUpParameter param(version); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | return SendApiRequest(LocoApiId::kGetUp, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kGetUp, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 404 | * @brief The robot gets up to specified mode, either kWalking or kSoccer | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 405 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 406 | * @note GetUpVersion::kV2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 407 | * @note T2 supports kV1 with walking mode, but soccer mode is disabled on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 408 | * T2. T1_7DofArm returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 409 | * kRpcStatusCodeServerRefused because hand actions are disabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 410 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | * @param mode target mode after getting up, options are: kWalking, kSoccer | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 412 | * @param version get-up behavior version, options are: kV1, kV2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 413 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 415 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 416 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 417 | int32_t GetUpWithMode(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) { | Statement / continuation | Contributes int32_t GetUpWithMode(booster::robot::RobotMode mode, GetUpVersion version = GetUpVersion::kV1) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | GetUpWithModeParameter param(mode, version); | Statement / continuation | Contributes GetUpWithModeParameter param(mode, version); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | return SendApiRequest(LocoApiId::kGetUpWithMode, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kGetUpWithMode, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 424 | * @brief The robot executes a powerful kicking motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 425 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 427 | * @note The RPC handler has no model-name gate. T1 provides the intended | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 428 | * shooting motion; a robot without a valid transition to that motion returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 429 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 430 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 432 | int32_t Shoot() { | Statement / continuation | Contributes int32_t Shoot() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | return SendApiRequest(LocoApiId::kShoot, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kShoot, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 435 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 436 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 437 | * @brief Move hand end-effector to a target posture(position & orientation) with an auxiliary point | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 438 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 439 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 440 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 441 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 442 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 444 | * It contains position & orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 445 | * @param aux_posture Represents the auxiliary point on the end-effector's motion arc trajectory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 446 | * @param time_millis Specifies the duration, in milliseconds, for completing the movement. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 447 | * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 448 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 449 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 450 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 451 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 452 | int32_t MoveHandEndEffectorWithAux(const Posture &target_posture, const Posture &aux_posture, int time_millis, HandIndex hand_index) { | Statement / continuation | Contributes int32_t MoveHandEndEffectorWithAux(const Posture &target_posture, const Posture &aux_posture, int time_millis, HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 453 | MoveHandEndEffectorParameter move_hand(target_posture, aux_posture, time_millis, hand_index); | Statement / continuation | Contributes MoveHandEndEffectorParameter move_hand(target_posture, aux_posture, time_millis, hand_index); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | std::string param = move_hand.ToJson().dump(); | Configuration field | Sets std to :string param = move_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 459 | * @brief Move hand end-effector with a target posture(position & orientation) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 460 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 461 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 462 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 463 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 464 | * @deprecated This API will be removed in a future version. Use | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 465 | * MoveHandEndEffectorV2() instead. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 466 | * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 467 | * It contains position & orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 468 | * @param time_millis Specifies the duration, in milliseconds, for completing the movement. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 469 | * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 470 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 472 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 473 | * @details | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 474 | * **Reason for deprecation**: This API is deprecated due to an implicit rotational offset (rot) being applied to the target orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 475 | * The final orientation is calculated as orientation = rot * offset, which contradicts the parameter description of `target_posture`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 476 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 477 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 478 | int32_t MoveHandEndEffector(const Posture &target_posture, int time_millis, HandIndex hand_index) { | Statement / continuation | Contributes int32_t MoveHandEndEffector(const Posture &target_posture, int time_millis, HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, false); | Statement / continuation | Contributes MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 480 | std::string param = move_hand.ToJson().dump(); | Configuration field | Sets std to :string param = move_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 485 | * @brief Move hand end-effector with a target posture(position & orientation) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 486 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 487 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 488 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 489 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 490 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 491 | * @param target_posture Represents the target posture in base frame (torso frame) that the hand end-effector should reach. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 492 | * It contains position & orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 493 | * @param time_millis Specifies the duration, in milliseconds, for completing the movement. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 494 | * @param hand_index Identifies which hand the parameter refers to (for instance, left hand or right hand). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 495 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 497 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 498 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 499 | int32_t MoveHandEndEffectorV2(const Posture &target_posture, int time_millis, HandIndex hand_index) { | Statement / continuation | Contributes int32_t MoveHandEndEffectorV2(const Posture &target_posture, int time_millis, HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 500 | MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, true); | Statement / continuation | Contributes MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index, true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | std::string param = move_hand.ToJson().dump(); | Configuration field | Sets std to :string param = move_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kMoveHandEndEffector, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 506 | * @brief Move dual hand end-effector to target postures(position & orientation) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 507 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 508 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 509 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 510 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 511 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 512 | * @param left_target_posture Represents the target posture in base frame (torso frame) that the left hand end-effector should reach. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 513 | * It contains position & orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 514 | * @param right_target_posture Represents the target posture in base frame (torso frame) that the right hand end-effector should reach. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 515 | * It contains position & orientation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 516 | * @param time_millis Specifies the duration, in milliseconds, for completing the movement. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 517 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 518 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 519 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 520 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 521 | int32_t MoveDualHandEndEffector( | Statement / continuation | Contributes int32_t MoveDualHandEndEffector( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 522 | const Posture &left_target_posture, | Statement / continuation | Contributes const Posture &left_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 523 | const Posture &right_target_posture, | Statement / continuation | Contributes const Posture &right_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 524 | int time_millis) { | Statement / continuation | Contributes int time_millis) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 525 | MoveDualHandEndEffectorParameter move_dual_hand( | Statement / continuation | Contributes MoveDualHandEndEffectorParameter move_dual_hand( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 526 | left_target_posture, | Statement / continuation | Contributes left_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | right_target_posture, | Statement / continuation | Contributes right_target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 528 | time_millis); | Statement / continuation | Contributes time_millis); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 | std::string param = move_dual_hand.ToJson().dump(); | Configuration field | Sets std to :string param = move_dual_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | return SendApiRequest(LocoApiId::kMoveDualHandEndEffector, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kMoveDualHandEndEffector, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 531 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 532 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 533 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 534 | * @brief Stop hand end-effector movement | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 535 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 536 | * @note The handler has no model-name gate. If the planner action is not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 537 | * active, the service returns kRpcStatusCodeBadRequest. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 538 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 539 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 540 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 541 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 542 | int32_t StopHandEndEffector() { | Statement / continuation | Contributes int32_t StopHandEndEffector() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 543 | return SendApiRequest(LocoApiId::kStopHandEndEffector, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kStopHandEndEffector, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 547 | * @brief Control gripper | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 548 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 549 | * @note Requires a compatible gripper. Commands are refused in damping | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 550 | * mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 551 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 552 | * @param motion_param motion parameter, include position, force, velocity, see `GripperMotionParameter` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 553 | * @param mode gripper control mode, options are: kPosition, kForce, see `GripperControlMode` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 554 | * @param hand_index hand index, options are: kLeftHand, kRightHand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 555 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 556 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 557 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 558 | int32_t ControlGripper(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) { | Statement / continuation | Contributes int32_t ControlGripper(const GripperMotionParameter &motion_param, GripperControlMode mode, HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 559 | ControlGripperParameter control_gripper(motion_param, mode, hand_index); | Statement / continuation | Contributes ControlGripperParameter control_gripper(motion_param, mode, hand_index); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 560 | std::string param = control_gripper.ToJson().dump(); | Configuration field | Sets std to :string param = control_gripper.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | return SendApiRequest(LocoApiId::kControlGripper, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kControlGripper, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 562 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 564 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 565 | * @brief Get frame transform | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 566 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 567 | * @param src Source frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 568 | * @param dst Destination frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 569 | * @param[out] transform Calculated transform from `src` to `dst`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 570 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 571 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 572 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 573 | int32_t GetFrameTransform(Frame src, Frame dst, Transform &transform) { | Statement / continuation | Contributes int32_t GetFrameTransform(Frame src, Frame dst, Transform &transform) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 574 | GetFrameTransformParameter frame_transform(src, dst); | Statement / continuation | Contributes GetFrameTransformParameter frame_transform(src, dst); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | std::string param = frame_transform.ToJson().dump(); | Configuration field | Sets std to :string param = frame_transform.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 577 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetFrameTransform, param, resp); | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetFrameTransform, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 578 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 579 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 580 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 581 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | transform.FromJson(body_json); | Statement / continuation | Contributes transform.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 583 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 584 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 585 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 586 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 587 | * @brief Switches hand end-effector control mode on the legacy service backend. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 588 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 589 | * @param switch_on true to switch on, false to switch off | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 590 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 592 | * @deprecated The robot-state-manager RPC handler does not implement this ID | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 593 | * and returns kRpcStatusCodeBadRequest. The legacy LocoApiService handler | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 594 | * does implement it. Do not rely on this method unless the active server | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 595 | * backend is known. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 596 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 597 | int32_t SwitchHandEndEffectorControlMode(bool switch_on) { | Statement / continuation | Contributes int32_t SwitchHandEndEffectorControlMode(bool switch_on) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 598 | SwitchHandEndEffectorControlModeParameter switch_param(switch_on); | Statement / continuation | Contributes SwitchHandEndEffectorControlModeParameter switch_param(switch_on); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | std::string param = switch_param.ToJson().dump(); | Configuration field | Sets std to :string param = switch_param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | return SendApiRequest(LocoApiId::kSwitchHandEndEffectorControlMode, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kSwitchHandEndEffectorControlMode, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 601 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 602 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 603 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 604 | * @brief Handshake | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 605 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 606 | * @param action whether to start handshake action, options are: kHandOpen, kHandClose | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 607 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 608 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 609 | * @note The RPC handler has no model-name gate. A factory configuration | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 610 | * with this action disabled, including the current T1_7DofArm | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 611 | * configuration, returns kRpcStatusCodeServerRefused. An unavailable | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 612 | * action transition returns kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 613 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 614 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 615 | int32_t Handshake(HandAction action) { | Statement / continuation | Contributes int32_t Handshake(HandAction action) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 616 | HandshakeParameter handshake(action); | Statement / continuation | Contributes HandshakeParameter handshake(action); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 617 | std::string param = handshake.ToJson().dump(); | Configuration field | Sets std to :string param = handshake.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | return SendApiRequest(LocoApiId::kHandshake, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kHandshake, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 619 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 620 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 621 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 622 | * @brief Make the robot perform a hand-on-chest greeting | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 623 | * @note Supported model: T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 624 | * @note A lower request is accepted only while the raised greeting | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 625 | * trajectory is active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 626 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 627 | * @param up true to raise the hand to the chest, false to lower it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 628 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 630 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 631 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 632 | int32_t HandOnChestGreeting(bool up) { | Statement / continuation | Contributes int32_t HandOnChestGreeting(bool up) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 633 | HandOnChestGreetingParameter greeting_param(up); | Statement / continuation | Contributes HandOnChestGreetingParameter greeting_param(up); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 | std::string param = greeting_param.ToJson().dump(); | Configuration field | Sets std to :string param = greeting_param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | return SendApiRequest(LocoApiId::kHandOnChestGreeting, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kHandOnChestGreeting, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 636 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 637 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 638 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 639 | * @brief Control dexterous hand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 640 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 641 | * @note Requires a compatible dexterous hand. Commands are refused in | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 642 | * damping mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 643 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | * @param finger_params finger parameters, include position, force, speed, see `DexterousFingerParameter` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 645 | * @param hand_index hand index, options are: kLeftHand, kRightHand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 646 | * @param hand_type hand type, options are: kInspireHand, kInspireTouchHand, kRevoHand | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 647 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 648 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 649 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 650 | int32_t ControlDexterousHand(const std::vector&lt;DexterousFingerParameter&gt; &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHandType::kInspireHand) { | Statement / continuation | Contributes int32_t ControlDexterousHand(const std::vector&lt;DexterousFingerParameter&gt; &finger_params, HandIndex hand_index, BoosterHandType hand_type = BoosterHan… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 651 | ControlDexterousHandParameter control_dexterous_hand(finger_params, hand_index, hand_type); | Statement / continuation | Contributes ControlDexterousHandParameter control_dexterous_hand(finger_params, hand_index, hand_type); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 652 | std::string param = control_dexterous_hand.ToJson().dump(); | Configuration field | Sets std to :string param = control_dexterous_hand.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | return SendApiRequest(LocoApiId::kControlDexterousHand, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kControlDexterousHand, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 654 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 657 | * @brief Make the robot perform a dance. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 658 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 659 | * @note A disabled shared action capability returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 660 | * kRpcStatusCodeServerRefused; if the configured planner cannot be started | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 661 | * or updated, the service returns kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 662 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 663 | * @param dance_id The identifier of the dance to be performed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 664 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 666 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 667 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 668 | int32_t Dance(DanceId dance_id) { | Statement / continuation | Contributes int32_t Dance(DanceId dance_id) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 669 | DanceParameter dance(dance_id); | Statement / continuation | Contributes DanceParameter dance(dance_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 670 | std::string param = dance.ToJson().dump(); | Configuration field | Sets std to :string param = dance.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | return SendApiRequest(LocoApiId::kDance, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kDance, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 672 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 673 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 674 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 675 | * @brief Plays an audio file through the robot sound service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 676 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 677 | * @note Requires the sound service and output hardware. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 678 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 679 | * @param sound_file_path Non-empty path accessible to the robot service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 680 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 681 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 682 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 683 | int32_t PlaySound(const std::string &sound_file_path) { | Statement / continuation | Contributes int32_t PlaySound(const std::string &sound_file_path) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 684 | PlaySoundParameter play_sound(sound_file_path); | Statement / continuation | Contributes PlaySoundParameter play_sound(sound_file_path); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 685 | std::string param = play_sound.ToJson().dump(); | Configuration field | Sets std to :string param = play_sound.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | return SendApiRequest(LocoApiId::kPlaySound, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kPlaySound, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 687 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 688 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 689 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 690 | * @brief Stop sound | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 691 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 692 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 693 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 694 | int32_t StopSound() { | Statement / continuation | Contributes int32_t StopSound() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 695 | return SendApiRequest(LocoApiId::kStopSound, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kStopSound, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 696 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 697 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 698 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 699 | * @brief Enable or disable zero torque drag, depending on active state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 700 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 701 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 702 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 703 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 704 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 705 | * @param active true to enable, false to disable | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 706 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 707 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 708 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 709 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 710 | int32_t ZeroTorqueDrag(bool active) { | Statement / continuation | Contributes int32_t ZeroTorqueDrag(bool active) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 711 | ZeroTorqueDragParameter zero_torque_drag(active); | Statement / continuation | Contributes ZeroTorqueDragParameter zero_torque_drag(active); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 712 | std::string param = zero_torque_drag.ToJson().dump(); | Configuration field | Sets std to :string param = zero_torque_drag.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | return SendApiRequest(LocoApiId::kZeroTorqueDrag, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kZeroTorqueDrag, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 714 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 715 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 716 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 717 | * @brief Start or stop recording trajectory, depending on active state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 718 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 719 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 720 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 721 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 722 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 723 | * @param active true to start recording, false to stop | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 724 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 725 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 726 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 727 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 728 | int32_t RecordTrajectory(bool active) { | Statement / continuation | Contributes int32_t RecordTrajectory(bool active) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 729 | RecordTrajectoryParameter record_trajectory(active); | Statement / continuation | Contributes RecordTrajectoryParameter record_trajectory(active); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 730 | std::string param = record_trajectory.ToJson().dump(); | Configuration field | Sets std to :string param = record_trajectory.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | return SendApiRequest(LocoApiId::kRecordTrajectory, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kRecordTrajectory, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 732 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 733 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 734 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 735 | * @brief Replay trajectory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 736 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 737 | * @note The handler has no model-name gate; if the configured planner | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 738 | * cannot be started or updated, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 739 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 740 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 741 | * @param path Trajectory file path accessible to the robot service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 742 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 743 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 744 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 745 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 746 | int32_t ReplayTrajectory(std::string path) { | Statement / continuation | Contributes int32_t ReplayTrajectory(std::string path) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 747 | ReplayTrajectoryParameter replay_trajectory(path); | Statement / continuation | Contributes ReplayTrajectoryParameter replay_trajectory(path); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 748 | std::string param = replay_trajectory.ToJson().dump(); | Configuration field | Sets std to :string param = replay_trajectory.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | return SendApiRequest(LocoApiId::kReplayTrajectory, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kReplayTrajectory, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 750 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 751 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 752 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 753 | * @brief Make the robot perform a whole body dance. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 754 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 755 | * @note Values through WholeBodyDanceId::kMichaelDance1And2 supported model: K1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 756 | * @note WholeBodyDanceId::kBowAndArrow and kCharlestonDance supported model: T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 757 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 758 | * @param dance_id The identifier of the whole body dance to be performed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 759 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 760 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 761 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 762 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 763 | int32_t WholeBodyDance(WholeBodyDanceId dance_id) { | Statement / continuation | Contributes int32_t WholeBodyDance(WholeBodyDanceId dance_id) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 764 | WholeBodyDanceParameter dance_param(dance_id); | Statement / continuation | Contributes WholeBodyDanceParameter dance_param(dance_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 765 | std::string param = dance_param.ToJson().dump(); | Configuration field | Sets std to :string param = dance_param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | return SendApiRequest(LocoApiId::kWholeBodyDance, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kWholeBodyDance, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 767 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 768 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 769 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 770 | * @brief Make the UpperBodyCustomControl action start or stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 771 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 772 | * @note Low-level commands must use the matching model-specific joint | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 773 | * layout from b1_api_const.hpp. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 774 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 775 | * @param start true to start the action, false to stop it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 776 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 777 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 778 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 779 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 780 | int32_t UpperBodyCustomControl(bool start) { | Statement / continuation | Contributes int32_t UpperBodyCustomControl(bool start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 781 | UpperBodyCustomControlParameter upper_body_param(start); | Statement / continuation | Contributes UpperBodyCustomControlParameter upper_body_param(start); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 782 | std::string param = upper_body_param.ToJson().dump(); | Configuration field | Sets std to :string param = upper_body_param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | return SendApiRequest(LocoApiId::kUpperBodyCustomControl, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kUpperBodyCustomControl, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 784 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 785 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 786 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 787 | * @brief Reset the robot's odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 788 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 789 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 790 | int32_t ResetOdometry() { | Statement / continuation | Contributes int32_t ResetOdometry() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 791 | return SendApiRequest(LocoApiId::kResetOdometry, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kResetOdometry, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 792 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 793 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 794 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 795 | * @brief Loads a custom trained trajectory and its model configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 796 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 797 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 798 | * @param traj Trajectory file, model file, gains, scales, and joint-order | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 799 | * configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 800 | * @param[out] tid Service-assigned trajectory identifier used by activate | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 801 | * and unload operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 802 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 803 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 804 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 805 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 806 | int32_t LoadCustomTrainedTraj(const CustomTrainedTraj &traj, std::string &tid) { | Statement / continuation | Contributes int32_t LoadCustomTrainedTraj(const CustomTrainedTraj &traj, std::string &tid) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 807 | std::string param = traj.ToJson().dump(); | Configuration field | Sets std to :string param = traj.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 809 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kLoadCustomTrainedTraj, param, resp); | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kLoadCustomTrainedTraj, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 810 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 811 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 812 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 813 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 814 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | LoadCustomTrainedTrajResponse load_resp; | Statement / continuation | Contributes LoadCustomTrainedTrajResponse load_resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 816 | load_resp.FromJson(body_json); | Statement / continuation | Contributes load_resp.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 817 | tid = load_resp.tid_; | Configuration field | Sets tid to load_resp.tid_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 819 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 820 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 821 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 822 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 823 | * @brief Activate a loaded custom trained trajectory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 824 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 825 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 826 | * @param tid The trajectory ID to activate | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 827 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 828 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 829 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 830 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 831 | int32_t ActivateCustomTrainedTraj(const std::string &tid) { | Statement / continuation | Contributes int32_t ActivateCustomTrainedTraj(const std::string &tid) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 832 | CustomTrainedTrajParameter param_obj(tid); | Statement / continuation | Contributes CustomTrainedTrajParameter param_obj(tid); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 833 | std::string param = param_obj.ToJson().dump(); | Configuration field | Sets std to :string param = param_obj.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | return SendApiRequest(LocoApiId::kActivateCustomTrainedTraj, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kActivateCustomTrainedTraj, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 835 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 836 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 837 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 838 | * @brief Unload a custom trained trajectory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 839 | * @note Supported model: K1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 840 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 841 | * @param tid The trajectory ID to unload | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 842 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 843 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 844 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 845 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 846 | int32_t UnloadCustomTrainedTraj(const std::string &tid) { | Statement / continuation | Contributes int32_t UnloadCustomTrainedTraj(const std::string &tid) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 847 | CustomTrainedTrajParameter param_obj(tid); | Statement / continuation | Contributes CustomTrainedTrajParameter param_obj(tid); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 848 | std::string param = param_obj.ToJson().dump(); | Configuration field | Sets std to :string param = param_obj.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | return SendApiRequest(LocoApiId::kUnloadCustomTrainedTraj, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kUnloadCustomTrainedTraj, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 850 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 851 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 852 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 853 | * @brief Get trained trajectory runtime status (custom or built-in) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 854 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 855 | * @note T1 does not execute the trained-trajectory body controller and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 856 | * normally reports idle. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 857 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 858 | * @param[out] response status / traj_id | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 859 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 860 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 861 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 862 | int32_t GetTrainedTrajStatus(GetTrainedTrajStatusResponse &response) { | Statement / continuation | Contributes int32_t GetTrainedTrajStatus(GetTrainedTrajStatusResponse &response) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 863 | std::string param{}; | Configuration field | Sets std to :string param{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 865 | int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetTrainedTrajStatus, | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(LocoApiId::kGetTrainedTrajStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 866 | param, resp); | Statement / continuation | Contributes param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 867 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 868 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 869 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 870 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | response.FromJson(body_json); | Statement / continuation | Contributes response.FromJson(body_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 872 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 873 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 874 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 875 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 876 | * @brief Enter wbc gait | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 877 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 878 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 879 | * @note No model-name gate is applied. If the configured WBC gait cannot be | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 880 | * entered, the service returns kRpcStatusCodeStateTransitionFailed. Current | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 881 | * K1 factory software provides this path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 882 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 883 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 884 | int32_t EnterWBCGait() { | Statement / continuation | Contributes int32_t EnterWBCGait() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 885 | return SendApiRequest(LocoApiId::kEnterWBCGait, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kEnterWBCGait, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 886 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 887 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 888 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 889 | * @brief Exit WBC Gait | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 890 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 891 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 892 | * @note No model-name gate is applied. If the configured humanlike gait | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 893 | * cannot be entered, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 894 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 895 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 896 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 897 | int32_t ExitWBCGait() { | Statement / continuation | Contributes int32_t ExitWBCGait() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 898 | return SendApiRequest(LocoApiId::kExitWBCGait, ""); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kExitWBCGait, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 899 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 900 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 901 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 902 | * @brief Start or stop visual side-foot kick | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 903 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 904 | * @param start true to start visual kick, false to stop | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 905 | * @param version visual kick version, options are: kV1, kV2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 906 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 907 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 908 | * @note Neither version is rejected by model name. kV1 requests the base | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 909 | * visual-kick path. kV2 uses the WBC path where enabled by the factory | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 910 | * software and otherwise falls back to the configured non-WBC path. T1/T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 911 | * may therefore accept the request, but missing or unreachable motions return | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 912 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 913 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 914 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 915 | int32_t VisualKick(bool start, VisualKickVersion version = VisualKickVersion::kV1) { | Statement / continuation | Contributes int32_t VisualKick(bool start, VisualKickVersion version = VisualKickVersion::kV1) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 916 | VisualKickParameter parameter(start, version); | Statement / continuation | Contributes VisualKickParameter parameter(start, version); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 917 | std::string param = parameter.ToJson().dump(); | Configuration field | Sets std to :string param = parameter.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | return SendApiRequest(LocoApiId::kVisualKick, param); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kVisualKick, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 919 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 920 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 921 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 922 | * @brief Lion dance prepare | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 923 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 924 | * @details State transition rules: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 925 | * - Allowed entry from: Walking mode. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 926 | * - Allowed transition to: LionDanceMove or LionDanceStart. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 927 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 928 | * @param start true to enter Lion Dance prepare pose, false to exit. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 929 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 930 | * @note The current K1 factory software provides the required lion-dance | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 931 | * motion. The handler has no model-name gate; if the configured motion or | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 932 | * transition is unavailable, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 933 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 934 | * @note When preparation uses an asynchronous intermediate transition, a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 935 | * successful response confirms that the intermediate transition was | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 936 | * scheduled; it does not guarantee that the final preparation pose was | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 937 | * entered. Failure to release the fixed-arm state returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 938 | * kRpcStatusCodeInternalServerError. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 939 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 940 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 941 | int32_t LionDancePrepare(bool start) { | Statement / continuation | Contributes int32_t LionDancePrepare(bool start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 942 | LionDancePrepareParameter param(start); | Statement / continuation | Contributes LionDancePrepareParameter param(start); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 943 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | return SendApiRequest(LocoApiId::kLionDancePrepare, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kLionDancePrepare, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 945 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 946 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 947 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 948 | * @brief Lion dance start | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 949 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 950 | * @details State transition rules: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 951 | * - Allowed entry from: LionDancePrepare or LionDanceMove ONLY. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 952 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 953 | * @warning | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 954 | * STRICTLY PROHIBITED to enter from any other state. Doing so will | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 955 | * cause abrupt joint jumping (discontinuity) in the arm actuators, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 956 | * which poses a safety risk and may damage the hardware. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 957 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 958 | * @param dance_id The specific ID of the lion dance. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 959 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 960 | * @note The current K1 factory software provides the required lion-dance | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 961 | * motion. The handler has no model-name gate; if the configured motion or | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 962 | * transition is unavailable, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 963 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 964 | * @note Failure to apply the required fixed-arm state returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 965 | * kRpcStatusCodeInternalServerError before the motion is requested. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 966 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 967 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 968 | int32_t LionDanceStart(int dance_id) { | Statement / continuation | Contributes int32_t LionDanceStart(int dance_id) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 969 | LionDanceStartParameter param(dance_id); | Statement / continuation | Contributes LionDanceStartParameter param(dance_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 970 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | return SendApiRequest(LocoApiId::kLionDanceStart, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kLionDanceStart, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 972 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 973 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 974 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 975 | * @brief Lion dance move | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 976 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 977 | * @details State transition rules: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 978 | * - Allowed entry from: LionDancePrepare and Walk Gait. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 979 | * - Allowed transition to: LionDanceStart. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 980 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 981 | * @param start True to start movement synchronization, false to stop. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 982 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 983 | * @note The current K1 factory software provides the required lion-dance | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 984 | * motion. The handler has no model-name gate; if the configured motion or | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 985 | * transition is unavailable, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 986 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 987 | * @note Failure to change the required fixed-arm state returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 988 | * kRpcStatusCodeInternalServerError. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 989 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 990 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 991 | int32_t LionDanceMove(bool start) { | Statement / continuation | Contributes int32_t LionDanceMove(bool start) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 992 | LionDanceMoveParameter param{start}; | Statement / continuation | Contributes LionDanceMoveParameter param{start}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 993 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 994 | return SendApiRequest(LocoApiId::kLionDanceMove, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kLionDanceMove, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 995 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 996 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 997 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 998 | * @brief Switch robot gait type | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 999 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1000 | * @param gait_type gait type, options are: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1001 | * kWholeBodyHumanlikeGait, kHalfBodyHumanlikeGait, kHalfBodyHumanlikeGaitV2, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1002 | * kWholeBodyHumanlikeGaitV2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1003 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1004 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1005 | * @note The server maps each GaitType to a body control without a model-name | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1006 | * gate. Current graphs broadly provide kHalfBodyHumanlikeGaitV2, while the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1007 | * other values are primarily configured on K1. If the mapped body control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1008 | * cannot be selected, the service returns | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1009 | * kRpcStatusCodeStateTransitionFailed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1010 | * @see @ref b1_loco_model_support_matrix | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1011 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1012 | int32_t SwitchGait(GaitType gait_type) { | Statement / continuation | Contributes int32_t SwitchGait(GaitType gait_type) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1013 | SwitchGaitParameter param(gait_type); | Statement / continuation | Contributes SwitchGaitParameter param(gait_type); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1014 | std::string json = param.ToJson().dump(); | Configuration field | Sets std to :string json = param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1015 | return SendApiRequest(LocoApiId::kSwitchGait, json); | Statement / continuation | Contributes return SendApiRequest(LocoApiId::kSwitchGait, json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1016 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1017 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1018 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1019 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; ///&lt; Underlying locomotion RPC transport. | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_; ///&lt; Underlying locomotion RPC transport.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1020 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1021 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1022 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1023 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1024 | } // namespace booster::robot::b1 | Statement / continuation | Contributes } // namespace booster::robot::b1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1025 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1026 | #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ | Preprocessor directive | Applies #endif // __BOOSTER_ROBOTICS_SDK_B1_LOCO_CLIENT_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

