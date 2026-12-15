# C++ bridge and command authorization

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 38–69

Read watchdog and physical master enable.

```cpp
  38                    declare_parameter<int>(
  39                        "watchdog_ms",
  40                        500)))
  41      {
  42          const bool sdk_backend_enabled =
  43              declare_parameter<bool>(
  44                  "sdk_backend_enabled",
  45                  false
  46              );
  47  
  48          physical_execution_enabled_ =
  49              declare_parameter<bool>(
  50                  "physical_execution_enabled",
  51                  false
  52              );
  53  
  54  
  55          const int sdk_domain_id =
  56              declare_parameter<int>(
  57                  "sdk_domain_id",
  58                  0
  59              );
  60  
  61          const std::string sdk_network_interface =
  62              declare_parameter<std::string>(
  63                  "sdk_network_interface",
  64                  ""
  65              );
  66  
  67          wrapper_.Initialize(
  68              "ros2-teleop-dry-run");
  69  
```

## Lines 205–252

Subscribe to command and authorization endpoints.

```cpp
 205              "ROS 2 teleop active");
 206  
 207  
 208          cmd_vel_subscriber_ =
 209              create_subscription<
 210                  geometry_msgs::msg::Twist>(
 211                      "/booster_t2/teleop/cmd_vel",
 212                      10,
 213                      std::bind(
 214                          &BoosterT2TeleopNode::
 215                              HandleCmdVel,
 216                          this,
 217                          std::placeholders::_1));
 218  
 219  
 220          deadman_subscriber_ =
 221              create_subscription<
 222                  std_msgs::msg::Bool>(
 223                      "/booster_t2/teleop/deadman",
 224                      10,
 225                      std::bind(
 226                          &BoosterT2TeleopNode::
 227                              HandleDeadman,
 228                          this,
 229                          std::placeholders::_1));
 230  
 231  
 232          execute_subscriber_ =
 233              create_subscription<
 234                  std_msgs::msg::Bool>(
 235                      "/booster_t2/teleop/execute_enable",
 236                      10,
 237                      std::bind(
 238                          &BoosterT2TeleopNode::
 239                              HandleExecuteRequest,
 240                          this,
 241                          std::placeholders::_1));
 242  
 243  
 244          status_publisher_ =
 245              create_publisher<
 246                  std_msgs::msg::String>(
 247                      "/booster_t2/teleop/status",
 248                      10);
 249  
 250  
 251          watchdog_timer_ =
 252              create_wall_timer(
```

## Lines 430–467

Require all decision conditions before requesting execution.

```cpp
 430               * Every condition below must be true before the wrapper may
 431               * dispatch this velocity command to B1LocoClient::MoveCommand().
 432               *
 433               * The physical_execution_enabled parameter defaults to false.
 434               */
 435              request.execute =
 436                  physical_execution_enabled_ &&
 437                  sdk_backend_ready_ &&
 438                  decision.valid &&
 439                  !decision.stop_required &&
 440                  decision.deadman &&
 441                  decision.execute_requested &&
 442                  decision.watchdog_ok &&
 443                  decision.finite &&
 444                  decision.limits_ok;
 445  
 446  
 447              const auto wrapper_result =
 448                  wrapper_.Request(
 449                      request);
 450  
 451  
 452              if(wrapper_result.executed)
 453              {
 454                  physical_motion_active_ =
 455                      true;
 456              }
 457  
 458  
 459              if(!wrapper_result.accepted)
 460              {
 461                  decision.valid =
 462                      false;
 463  
 464  
 465                  decision.stop_required =
 466                      true;
 467  
```

## Lines 535–571

Watchdog stop and status publication.

```cpp
 535  
 536      void HandleWatchdog()
 537      {
 538          /*
 539           * Evaluate the stale-command watchdog and always publish
 540           * the current decision.
 541           *
 542           * Continuous status publication is intentional:
 543           *
 544           * - late ROS subscribers immediately receive current state
 545           * - the dashboard can attach at any time
 546           * - status does not depend on subscribing before an event
 547           */
 548          const auto current =
 549              teleop_core_.EvaluateWatchdog();
 550  
 551          /*
 552           * AUTO_STOP_WATCHDOG
 553           */
 554          if(
 555              current.stop_required &&
 556              current.reason == "WATCHDOG_TIMEOUT"
 557          )
 558          {
 559              RequestPhysicalStop(
 560                  "watchdog timeout"
 561              );
 562          }
 563  
 564  
 565  
 566          PublishDecision(
 567              current);
 568      }
 569  
 570  
 571      void PublishDecision(
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
