# Source atlas · Part 19

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_018.md) · [Next part](part_020.md)

<a id="f-16bf7b474ffa98"></a>

#### 10.202 Booster_T2/CMakeLists.txt

- Package and format — · cmake · mode depends on caller. 1476 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cmake
    1  cmake_minimum_required(VERSION 3.16)
    2  
    3  project(
    4      booster_t2_project
    5      VERSION 0.1.0
    6      LANGUAGES CXX
    7  )
    8  
    9  set(CMAKE_CXX_STANDARD 17)
   10  set(CMAKE_CXX_STANDARD_REQUIRED ON)
   11  
   12  find_package(Threads REQUIRED)
   13  
   14  set(
   15      BOOSTER_SDK_ROOT
   16      "${CMAKE_CURRENT_SOURCE_DIR}/sdk/booster_robotics_sdk"
   17  )
   18  
   19  include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/BoosterSdkLibrary.cmake")
   20  
   21  add_library(
   22      booster_t2_core
   23  
   24      src/core/mock_robot.cpp
   25      src/core/booster_sdk_robot.cpp
   26      src/core/state_store.cpp
   27      src/core/mock_state_source.cpp
   28      src/core/health_monitor.cpp
   29      src/core/diagnostics.cpp
   30      src/core/profile.cpp
   31      src/core/config_loader.cpp
   32      src/core/application.cpp
   33      src/core/discovery.cpp    src/core/mock_discovery.cpp    src/core/booster_discovery.cpp    src/core/discovery_service.cpp    src/core/identity_store.cpp    src/core/discovery_formatter.cpp    src/core/robot_mode_status.cpp    src/core/mock_mode_status_provider.cpp    src/core/mode_status_store.cpp    src/core/mode_status_formatter.cpp    src/core/mode_status_service.cpp    src/core/low_level_state.cpp    src/core/mock_low_level_state_source.cpp    src/core/low_level_state_store.cpp    src/core/low_level_state_monitor.cpp    src/core/low_level_state_formatter.cpp    src/core/low_level_state_service.cpp    src/core/imu_state.cpp    src/core/mock_imu_source.cpp    src/core/imu_store.cpp    src/core/imu_monitor.cpp    src/core/imu_validator.cpp    src/core/imu_formatter.cpp    src/core/imu_service.cpp    src/core/odometry_state.cpp    src/core/mock_odometry_source.cpp    src/core/odometry_store.cpp    src/core/odometry_monitor.cpp    src/core/odometry_validator.cpp    src/core/odometry_continuity.cpp    src/core/odometry_formatter.cpp    src/core/odometry_service.cpp    src/core/remote_controller_state.cpp    src/core/mock_remote_controller_source.cpp    src/core/remote_controller_store.cpp    src/core/remote_controller_monitor.cpp    src/core/remote_controller_validator.cpp    src/core/remote_controller_formatter.cpp    src/core/remote_controller_service.cpp    src/core/posture_control.cpp    src/core/posture_gate.cpp    src/core/mock_posture_controller.cpp    src/core/posture_store.cpp    src/core/posture_formatter.cpp    src/core/posture_service.cpp    src/core/linear_motion.cpp    src/core/linear_motion_gate.cpp    src/core/linear_motion_validator.cpp    src/core/mock_linear_motion_controller.cpp    src/core/linear_motion_store.cpp    src/core/linear_motion_formatter.cpp    src/core/linear_motion_service.cpp    src/core/lateral_motion.cpp    src/core/lateral_motion_gate.cpp    src/core/lateral_motion_validator.cpp    src/core/mock_lateral_motion_controller.cpp    src/core/lateral_motion_store.cpp    src/core/lateral_motion_formatter.cpp    src/core/lateral_motion_service.cpp    src/core/turning_motion.cpp    src/core/turning_motion_gate.cpp    src/core/turning_motion_validator.cpp    src/core/mock_turning_motion_controller.cpp    src/core/turning_motion_store.cpp    src/core/turning_motion_formatter.cpp    src/core/turning_motion_service.cpp    src/core/omni_motion.cpp    src/core/omni_motion_gate.cpp    src/core/omni_motion_validator.cpp    src/core/mock_omni_motion_controller.cpp    src/core/omni_motion_store.cpp    src/core/omni_motion_formatter.cpp    src/core/omni_motion_service.cpp    src/core/locomotion_supervisor.cpp    src/core/locomotion_supervisor_formatter.cpp    src/core/locomotion_watchdog.cpp    src/core/head_control.cpp    src/core/head_control_gate.cpp    src/core/head_control_validator.cpp    src/core/mock_head_controller.cpp    src/core/head_control_store.cpp    src/core/head_control_formatter.cpp    src/core/head_control_service.cpp    src/core/arm_state.cpp    src/core/mock_arm_state_source.cpp    src/core/arm_state_validator.cpp    src/core/arm_state_store.cpp    src/core/arm_state_monitor.cpp    src/core/arm_state_formatter.cpp    src/core/arm_state_service.cpp    src/core/builtin_action.cpp    src/core/builtin_action_gate.cpp    src/core/mock_builtin_action_controller.cpp    src/core/builtin_action_store.cpp    src/core/builtin_action_formatter.cpp    src/core/builtin_action_service.cpp    src/core/end_effector_capability.cpp    src/core/t2_end_effector_capabilities.cpp    src/core/end_effector_guard.cpp    src/core/end_effector_formatter.cpp    src/core/end_effector_service.cpp    src/core/gripper_control.cpp    src/core/gripper_validator.cpp    src/core/gripper_gate.cpp    src/core/mock_gripper_controller.cpp    src/core/gripper_store.cpp    src/core/gripper_formatter.cpp    src/core/gripper_service.cpp    src/core/dexterous_hand.cpp    src/core/dexterous_hand_validator.cpp    src/core/dexterous_hand_gate.cpp    src/core/mock_dexterous_hand_controller.cpp    src/core/dexterous_hand_store.cpp    src/core/dexterous_hand_formatter.cpp    src/core/dexterous_hand_service.cpp    src/core/extended_action_capability.cpp    src/core/extended_action_formatter.cpp    src/core/action_validation.cpp    src/core/action_validator.cpp    src/core/action_validation_store.cpp    src/core/action_validation_formatter.cpp    src/core/action_validation_service.cpp    src/core/action_sequence.cpp    src/core/mock_action_sequence_backend.cpp    src/core/action_sequence_executor.cpp    src/core/action_sequence_store.cpp    src/core/action_sequence_formatter.cpp    src/core/trained_trajectory.cpp    src/core/trained_trajectory_validator.cpp    src/core/mock_trained_trajectory_backend.cpp    src/core/trained_trajectory_service.cpp    src/core/trained_trajectory_formatter.cpp    src/core/keyboard_teleop.cpp    src/core/keyboard_teleop_mapper.cpp    src/core/keyboard_teleop_evaluator.cpp    src/core/keyboard_teleop_formatter.cpp    src/core/gamepad_teleop.cpp    src/core/gamepad_axis.cpp    src/core/gamepad_teleop_mapper.cpp    src/core/gamepad_teleop_evaluator.cpp    src/core/linux_gamepad.cpp    src/core/gamepad_teleop_formatter.cpp    src/core/telemetry_record.cpp    src/core/telemetry_validator.cpp    src/core/telemetry_formatter.cpp    src/core/telemetry_logger.cpp
   34  
   35      src/core/replay_data.cpp
   36      src/core/replay_loader.cpp
   37      src/core/replay_validator.cpp
   38      src/core/replay_engine.cpp
   39      src/core/replay_formatter.cpp
   40  
   41      src/core/application_state_machine.cpp
   42      src/core/application_state_formatter.cpp
   43  
   44      src/core/booster_t2_wrapper.cpp
   45      src/core/booster_t2_wrapper_formatter.cpp
   46  )
   47  
   48  target_include_directories(
   49      booster_t2_core
   50  
   51      PUBLIC
   52          ${CMAKE_CURRENT_SOURCE_DIR}/include
   53  
   54      PRIVATE
   55          ${BOOSTER_SDK_ROOT}/include
   56  )
   57  
   58  target_link_libraries(
   59      booster_t2_core
   60  
   61      PRIVATE
   62          ${BOOSTER_SDK_LIBRARY}
   63          Threads::Threads
   64          ${CMAKE_DL_LIBS}
   65          rt
   66  )
   67  
   68  add_executable(
   69      test_mock_robot
   70      tests/test_mock_robot.cpp
   71  )
   72  
   73  target_link_libraries(
   74      test_mock_robot
   75  
   76      PRIVATE
   77          booster_t2_core
   78  )
   79  
   80  
   81  
   82  add_executable(
   83      test_health_monitor
   84      tests/test_health_monitor.cpp
   85  )
   86  
   87  target_link_libraries(
   88      test_health_monitor
   89      PRIVATE
   90          booster_t2_core
   91  )
   92  
   93  add_executable(
   94      test_state_store
   95      tests/test_state_store.cpp
   96  )
   97  
   98  target_link_libraries(
   99      test_state_store
  100      PRIVATE
  101          booster_t2_core
  102  )
  103  
  104  add_executable(
  105      test_booster_sdk_robot
  106      tests/test_booster_sdk_robot.cpp
  107  )
  108  
  109  target_link_libraries(
  110      test_booster_sdk_robot
  111  
  112      PRIVATE
  113          booster_t2_core
  114  )
  115  
  116  
  117  add_executable(
  118      test_diagnostics
  119      tests/test_diagnostics.cpp
  120  )
  121  
  122  target_link_libraries(
  123      test_diagnostics
  124      PRIVATE
  125          booster_t2_core
  126  )
  127  
  128  add_executable(
  129      booster_diagnostics
  130      tools/booster_diagnostics.cpp
  131  )
  132  
  133  target_link_libraries(
  134      booster_diagnostics
  135      PRIVATE
  136          booster_t2_core
  137  )
  138  
  139  
  140  add_executable(
  141      test_config_loader
  142      tests/test_config_loader.cpp
  143  )
  144  
  145  target_link_libraries(
  146      test_config_loader
  147      PRIVATE
  148          booster_t2_core
  149  )
  150  
  151  add_executable(
  152      booster_profile
  153      tools/booster_profile.cpp
  154  )
  155  
  156  target_link_libraries(
  157      booster_profile
  158      PRIVATE
  159          booster_t2_core
  160  )
  161  
  162  
  163  add_executable(
  164      test_application_factory
  165      tests/test_application_factory.cpp
  166  )
  167  
  168  target_link_libraries(
  169      test_application_factory
  170      PRIVATE
  171          booster_t2_core
  172  )
  173  
  174  add_executable(
  175      booster_app
  176      tools/booster_app.cpp
  177  )
  178  
  179  target_link_libraries(
  180      booster_app
  181      PRIVATE
  182          booster_t2_core
  183  )
  184  
  185  
  186  add_executable(
  187      test_discovery_model
  188      tests/test_discovery_model.cpp
  189  )
  190  
  191  target_link_libraries(
  192      test_discovery_model
  193      PRIVATE
  194          booster_t2_core
  195  )
  196  
  197  # ============================================================
  198  # Section 06 - SDK initialization and robot discovery
  199  # ============================================================
  200  
  201  add_executable(
  202      test_discovery
  203      tests/test_discovery.cpp
  204  )
  205  
  206  target_link_libraries(
  207      test_discovery
  208      PRIVATE
  209          booster_t2_core
  210  )
  211  
  212  add_executable(
  213      booster_discover
  214      tools/booster_discover.cpp
  215  )
  216  
  217  target_link_libraries(
  218      booster_discover
  219      PRIVATE
  220          booster_t2_core
  221  )
  222  
  223  
  224  # ============================================================
  225  # Section 06-08 ~ 06-11
  226  # Real Booster T2 read-only DDS probe
  227  # Compile now; execute only with physical T2.
  228  # ============================================================
  229  
  230  add_executable(
  231      booster_real_readonly_probe
  232      tools/booster_real_readonly_probe.cpp
  233  )
  234  
  235  target_include_directories(
  236      booster_real_readonly_probe
  237      PRIVATE
  238          ${BOOSTER_SDK_ROOT}/include
  239  )
  240  
  241  target_link_libraries(
  242      booster_real_readonly_probe
  243      PRIVATE
  244          booster_t2_core
  245          ${BOOSTER_SDK_LIBRARY}
  246          Threads::Threads
  247          dl
  248          rt
  249  )
  250  
  251  
  252  # ============================================================
  253  # Section 07 - Robot mode and status APIs
  254  # ============================================================
  255  
  256  add_executable(
  257      test_mode_status
  258      tests/test_mode_status.cpp
  259  )
  260  
  261  target_link_libraries(
  262      test_mode_status
  263      PRIVATE
  264          booster_t2_core
  265  )
  266  
  267  add_executable(
  268      booster_mode_status
  269      tools/booster_mode_status.cpp
  270  )
  271  
  272  target_link_libraries(
  273      booster_mode_status
  274      PRIVATE
  275          booster_t2_core
  276  )
  277  
  278  add_executable(
  279      booster_real_mode_status_probe
  280      tools/booster_real_mode_status_probe.cpp
  281  )
  282  
  283  target_include_directories(
  284      booster_real_mode_status_probe
  285      PRIVATE
  286          ${BOOSTER_SDK_ROOT}/include
  287  )
  288  
  289  target_link_libraries(
  290      booster_real_mode_status_probe
  291      PRIVATE
  292          booster_t2_core
  293          ${BOOSTER_SDK_LIBRARY}
  294          Threads::Threads
  295          dl
  296          rt
  297  )
  298  
  299  
  300  # ============================================================
  301  # Section 08 - Low-level state monitoring
  302  # ============================================================
  303  
  304  add_executable(
  305      test_low_level_state
  306      tests/test_low_level_state.cpp
  307  )
  308  
  309  target_link_libraries(
  310      test_low_level_state
  311      PRIVATE
  312          booster_t2_core
  313  )
  314  
  315  add_executable(
  316      booster_low_state
  317      tools/booster_low_state.cpp
  318  )
  319  
  320  target_link_libraries(
  321      booster_low_state
  322      PRIVATE
  323          booster_t2_core
  324  )
  325  
  326  add_executable(
  327      booster_real_low_state_probe
  328      tools/booster_real_low_state_probe.cpp
  329  )
  330  
  331  target_include_directories(
  332      booster_real_low_state_probe
  333      PRIVATE
  334          ${BOOSTER_SDK_ROOT}/include
  335  )
  336  
  337  target_link_libraries(
  338      booster_real_low_state_probe
  339      PRIVATE
  340          booster_t2_core
  341          ${BOOSTER_SDK_LIBRARY}
  342          Threads::Threads
  343          dl
  344          rt
  345  )
  346  
  347  
  348  # ============================================================
  349  # Section 09 - IMU monitoring and validation
  350  # ============================================================
  351  
  352  add_executable(
  353      test_imu
  354      tests/test_imu.cpp
  355  )
  356  
  357  target_link_libraries(
  358      test_imu
  359      PRIVATE
  360          booster_t2_core
  361  )
  362  
  363  add_executable(
  364      booster_imu
  365      tools/booster_imu.cpp
  366  )
  367  
  368  target_link_libraries(
  369      booster_imu
  370      PRIVATE
  371          booster_t2_core
  372  )
  373  
  374  add_executable(
  375      booster_real_imu_probe
  376      tools/booster_real_imu_probe.cpp
  377  )
  378  
  379  target_include_directories(
  380      booster_real_imu_probe
  381      PRIVATE
  382          ${BOOSTER_SDK_ROOT}/include
  383  )
  384  
  385  target_link_libraries(
  386      booster_real_imu_probe
  387      PRIVATE
  388          booster_t2_core
  389          ${BOOSTER_SDK_LIBRARY}
  390          Threads::Threads
  391          dl
  392          rt
  393  )
  394  
  395  
  396  # ============================================================
  397  # Section 10 - Odometry / pose monitoring
  398  # ============================================================
  399  
  400  add_executable(
  401      test_odometry
  402      tests/test_odometry.cpp
  403  )
  404  
  405  target_link_libraries(
  406      test_odometry
  407      PRIVATE
  408          booster_t2_core
  409  )
  410  
  411  add_executable(
  412      booster_odometry
  413      tools/booster_odometry.cpp
  414  )
  415  
  416  target_link_libraries(
  417      booster_odometry
  418      PRIVATE
  419          booster_t2_core
  420  )
  421  
  422  add_executable(
  423      booster_real_odometry_probe
  424      tools/booster_real_odometry_probe.cpp
  425  )
  426  
  427  target_include_directories(
  428      booster_real_odometry_probe
  429      PRIVATE
  430          ${BOOSTER_SDK_ROOT}/include
  431  )
  432  
  433  target_link_libraries(
  434      booster_real_odometry_probe
  435      PRIVATE
  436          booster_t2_core
  437          ${BOOSTER_SDK_LIBRARY}
  438          Threads::Threads
  439          dl
  440          rt
  441  )
  442  
  443  
  444  # ============================================================
  445  # Section 11 - Remote controller / gamepad monitoring
  446  # ============================================================
  447  
  448  add_executable(
  449      test_remote_controller
  450      tests/test_remote_controller.cpp
  451  )
  452  
  453  target_link_libraries(
  454      test_remote_controller
  455      PRIVATE
  456          booster_t2_core
  457  )
  458  
  459  add_executable(
  460      booster_remote_controller
  461      tools/booster_remote_controller.cpp
  462  )
  463  
  464  target_link_libraries(
  465      booster_remote_controller
  466      PRIVATE
  467          booster_t2_core
  468  )
  469  
  470  add_executable(
  471      booster_real_remote_controller_probe
  472      tools/booster_real_remote_controller_probe.cpp
  473  )
  474  
  475  target_include_directories(
  476      booster_real_remote_controller_probe
  477      PRIVATE
  478          ${BOOSTER_SDK_ROOT}/include
  479  )
  480  
  481  target_link_libraries(
  482      booster_real_remote_controller_probe
  483      PRIVATE
  484          booster_t2_core
  485          ${BOOSTER_SDK_LIBRARY}
  486          Threads::Threads
  487          dl
  488          rt
  489  )
  490  
  491  
  492  # ============================================================
  493  # Section 12 - Standing / posture APIs
  494  # ============================================================
  495  
  496  add_executable(
  497      test_posture
  498      tests/test_posture.cpp
  499  )
  500  
  501  target_link_libraries(
  502      test_posture
  503      PRIVATE
  504          booster_t2_core
  505  )
  506  
  507  add_executable(
  508      booster_posture
  509      tools/booster_posture.cpp
  510  )
  511  
  512  target_link_libraries(
  513      booster_posture
  514      PRIVATE
  515          booster_t2_core
  516  )
  517  
  518  add_executable(
  519      booster_real_posture_probe
  520      tools/booster_real_posture_probe.cpp
  521  )
  522  
  523  target_include_directories(
  524      booster_real_posture_probe
  525      PRIVATE
  526          ${BOOSTER_SDK_ROOT}/include
  527  )
  528  
  529  target_link_libraries(
  530      booster_real_posture_probe
  531      PRIVATE
  532          booster_t2_core
  533          ${BOOSTER_SDK_LIBRARY}
  534          Threads::Threads
  535          dl
  536          rt
  537  )
  538  
  539  
  540  # ============================================================
  541  # Section 13 - Forward / backward locomotion
  542  # ============================================================
  543  
  544  add_executable(
  545      test_linear_motion
  546      tests/test_linear_motion.cpp
  547  )
  548  
  549  target_link_libraries(
  550      test_linear_motion
  551      PRIVATE
  552          booster_t2_core
  553  )
  554  
  555  add_executable(
  556      booster_linear_motion
  557      tools/booster_linear_motion.cpp
  558  )
  559  
  560  target_link_libraries(
  561      booster_linear_motion
  562      PRIVATE
  563          booster_t2_core
  564  )
  565  
  566  add_executable(
  567      booster_real_linear_motion_probe
  568      tools/booster_real_linear_motion_probe.cpp
  569  )
  570  
  571  target_include_directories(
  572      booster_real_linear_motion_probe
  573      PRIVATE
  574          ${BOOSTER_SDK_ROOT}/include
  575  )
  576  
  577  target_link_libraries(
  578      booster_real_linear_motion_probe
  579      PRIVATE
  580          booster_t2_core
  581          ${BOOSTER_SDK_LIBRARY}
  582          Threads::Threads
  583          dl
  584          rt
  585  )
  586  
  587  
  588  # ============================================================
  589  # Section 14 - Lateral locomotion
  590  # ============================================================
  591  
  592  add_executable(
  593      test_lateral_motion
  594      tests/test_lateral_motion.cpp
  595  )
  596  
  597  target_link_libraries(
  598      test_lateral_motion
  599      PRIVATE
  600          booster_t2_core
  601  )
  602  
  603  add_executable(
  604      booster_lateral_motion
  605      tools/booster_lateral_motion.cpp
  606  )
  607  
  608  target_link_libraries(
  609      booster_lateral_motion
  610      PRIVATE
  611          booster_t2_core
  612  )
  613  
  614  add_executable(
  615      booster_real_lateral_motion_probe
  616      tools/booster_real_lateral_motion_probe.cpp
  617  )
  618  
  619  target_include_directories(
  620      booster_real_lateral_motion_probe
  621      PRIVATE
  622          ${BOOSTER_SDK_ROOT}/include
  623  )
  624  
  625  target_link_libraries(
  626      booster_real_lateral_motion_probe
  627      PRIVATE
  628          booster_t2_core
  629          ${BOOSTER_SDK_LIBRARY}
  630          Threads::Threads
  631          dl
  632          rt
  633  )
  634  
  635  
  636  # ============================================================
  637  # Section 15 - Turning / yaw locomotion
  638  # ============================================================
  639  
  640  add_executable(
  641      test_turning_motion
  642      tests/test_turning_motion.cpp
  643  )
  644  
  645  target_link_libraries(
  646      test_turning_motion
  647      PRIVATE
  648          booster_t2_core
  649  )
  650  
  651  add_executable(
  652      booster_turning_motion
  653      tools/booster_turning_motion.cpp
  654  )
  655  
  656  target_link_libraries(
  657      booster_turning_motion
  658      PRIVATE
  659          booster_t2_core
  660  )
  661  
  662  add_executable(
  663      booster_real_turning_motion_probe
  664      tools/booster_real_turning_motion_probe.cpp
  665  )
  666  
  667  target_include_directories(
  668      booster_real_turning_motion_probe
  669      PRIVATE
  670          ${BOOSTER_SDK_ROOT}/include
  671  )
  672  
  673  target_link_libraries(
  674      booster_real_turning_motion_probe
  675      PRIVATE
  676          booster_t2_core
  677          ${BOOSTER_SDK_LIBRARY}
  678          Threads::Threads
  679          dl
  680          rt
  681  )
  682  
  683  
  684  # ============================================================
  685  # Section 16 - Omnidirectional locomotion
  686  # ============================================================
  687  
  688  add_executable(
  689      test_omni_motion
  690      tests/test_omni_motion.cpp
  691  )
  692  
  693  target_link_libraries(
  694      test_omni_motion
  695      PRIVATE
  696          booster_t2_core
  697  )
  698  
  699  add_executable(
  700      booster_omni_motion
  701      tools/booster_omni_motion.cpp
  702  )
  703  
  704  target_link_libraries(
  705      booster_omni_motion
  706      PRIVATE
  707          booster_t2_core
  708  )
  709  
  710  add_executable(
  711      booster_real_omni_motion_probe
  712      tools/booster_real_omni_motion_probe.cpp
  713  )
  714  
  715  target_include_directories(
  716      booster_real_omni_motion_probe
  717      PRIVATE
  718          ${BOOSTER_SDK_ROOT}/include
  719  )
  720  
  721  target_link_libraries(
  722      booster_real_omni_motion_probe
  723      PRIVATE
  724          booster_t2_core
  725          ${BOOSTER_SDK_LIBRARY}
  726          Threads::Threads
  727          dl
  728          rt
  729  )
  730  
  731  
  732  # ============================================================
  733  # Section 17 - Locomotion command supervisory gating
  734  # ============================================================
  735  
  736  add_executable(
  737      test_locomotion_supervisor
  738      tests/test_locomotion_supervisor.cpp
  739  )
  740  
  741  target_link_libraries(
  742      test_locomotion_supervisor
  743      PRIVATE
  744          booster_t2_core
  745  )
  746  
  747  add_executable(
  748      test_speed_limits
  749      tests/test_speed_limits.cpp
  750  )
  751  
  752  target_link_libraries(
  753      test_speed_limits
  754      PRIVATE
  755          booster_t2_core
  756  )
  757  
  758  add_executable(
  759      booster_locomotion_supervisor
  760      tools/booster_locomotion_supervisor.cpp
  761  )
  762  
  763  target_link_libraries(
  764      booster_locomotion_supervisor
  765      PRIVATE
  766          booster_t2_core
  767  )
  768  
  769  add_executable(
  770      booster_real_supervised_motion_probe
  771      tools/booster_real_supervised_motion_probe.cpp
  772  )
  773  
  774  target_include_directories(
  775      booster_real_supervised_motion_probe
  776      PRIVATE
  777          ${BOOSTER_SDK_ROOT}/include
  778  )
  779  
  780  target_link_libraries(
  781      booster_real_supervised_motion_probe
  782      PRIVATE
  783          booster_t2_core
  784          ${BOOSTER_SDK_LIBRARY}
  785          Threads::Threads
  786          dl
  787          rt
  788  )
  789  
  790  
  791  # ============================================================
  792  # Section 18 - Head control
  793  # ============================================================
  794  
  795  add_executable(
  796      test_head_control
  797      tests/test_head_control.cpp
  798  )
  799  
  800  target_link_libraries(
  801      test_head_control
  802      PRIVATE
  803          booster_t2_core
  804  )
  805  
  806  add_executable(
  807      booster_head_control
  808      tools/booster_head_control.cpp
  809  )
  810  
  811  target_link_libraries(
  812      booster_head_control
  813      PRIVATE
  814          booster_t2_core
  815  )
  816  
  817  add_executable(
  818      booster_real_head_control_probe
  819      tools/booster_real_head_control_probe.cpp
  820  )
  821  
  822  target_include_directories(
  823      booster_real_head_control_probe
  824      PRIVATE
  825          ${BOOSTER_SDK_ROOT}/include
  826  )
  827  
  828  target_link_libraries(
  829      booster_real_head_control_probe
  830      PRIVATE
  831          booster_t2_core
  832          ${BOOSTER_SDK_LIBRARY}
  833          Threads::Threads
  834          dl
  835          rt
  836  )
  837  
  838  
  839  # ============================================================
  840  # Section 19 - Read-only T2 arm state
  841  # ============================================================
  842  
  843  add_executable(
  844      test_arm_state
  845      tests/test_arm_state.cpp
  846  )
  847  
  848  target_link_libraries(
  849      test_arm_state
  850      PRIVATE
  851          booster_t2_core
  852  )
  853  
  854  add_executable(
  855      booster_arm_state
  856      tools/booster_arm_state.cpp
  857  )
  858  
  859  target_link_libraries(
  860      booster_arm_state
  861      PRIVATE
  862          booster_t2_core
  863  )
  864  
  865  add_executable(
  866      booster_real_arm_state_probe
  867      tools/booster_real_arm_state_probe.cpp
  868  )
  869  
  870  target_include_directories(
  871      booster_real_arm_state_probe
  872      PRIVATE
  873          ${BOOSTER_SDK_ROOT}/include
  874  )
  875  
  876  target_link_libraries(
  877      booster_real_arm_state_probe
  878      PRIVATE
  879          booster_t2_core
  880          ${BOOSTER_SDK_LIBRARY}
  881          Threads::Threads
  882          dl
  883          rt
  884  )
  885  
  886  
  887  # ============================================================
  888  # Section 20 - Official T2 built-in upper-body actions
  889  # ============================================================
  890  
  891  add_executable(
  892      test_builtin_action
  893      tests/test_builtin_action.cpp
  894  )
  895  
  896  target_link_libraries(
  897      test_builtin_action
  898      PRIVATE
  899          booster_t2_core
  900  )
  901  
  902  add_executable(
  903      booster_builtin_action
  904      tools/booster_builtin_action.cpp
  905  )
  906  
  907  target_link_libraries(
  908      booster_builtin_action
  909      PRIVATE
  910          booster_t2_core
  911  )
  912  
  913  add_executable(
  914      booster_real_builtin_action_probe
  915      tools/booster_real_builtin_action_probe.cpp
  916  )
  917  
  918  target_include_directories(
  919      booster_real_builtin_action_probe
  920      PRIVATE
  921          ${BOOSTER_SDK_ROOT}/include
  922  )
  923  
  924  target_link_libraries(
  925      booster_real_builtin_action_probe
  926      PRIVATE
  927          booster_t2_core
  928          ${BOOSTER_SDK_LIBRARY}
  929          Threads::Threads
  930          dl
  931          rt
  932  )
  933  
  934  
  935  # ============================================================
  936  # Section 21 - T2 end-effector capability guard
  937  # ============================================================
  938  
  939  add_executable(
  940      test_end_effector_capability
  941      tests/test_end_effector_capability.cpp
  942  )
  943  
  944  target_link_libraries(
  945      test_end_effector_capability
  946      PRIVATE
  947          booster_t2_core
  948  )
  949  
  950  add_executable(
  951      booster_end_effector_capability
  952      tools/booster_end_effector_capability.cpp
  953  )
  954  
  955  target_link_libraries(
  956      booster_end_effector_capability
  957      PRIVATE
  958          booster_t2_core
  959  )
  960  
  961  add_executable(
  962      booster_real_end_effector_probe
  963      tools/booster_real_end_effector_probe.cpp
  964  )
  965  
  966  target_include_directories(
  967      booster_real_end_effector_probe
  968      PRIVATE
  969          ${BOOSTER_SDK_ROOT}/include
  970  )
  971  
  972  target_link_libraries(
  973      booster_real_end_effector_probe
  974      PRIVATE
  975          booster_t2_core
  976          ${BOOSTER_SDK_LIBRARY}
  977          Threads::Threads
  978          dl
  979          rt
  980  )
  981  
  982  
  983  # ============================================================
  984  # Section 22 - T2 gripper control
  985  # ============================================================
  986  
  987  add_executable(
  988      test_gripper_control
  989      tests/test_gripper_control.cpp
  990  )
  991  
  992  target_link_libraries(
  993      test_gripper_control
  994      PRIVATE
  995          booster_t2_core
  996  )
  997  
  998  add_executable(
  999      booster_gripper
 1000      tools/booster_gripper.cpp
 1001  )
 1002  
 1003  target_link_libraries(
 1004      booster_gripper
 1005      PRIVATE
 1006          booster_t2_core
 1007  )
 1008  
 1009  add_executable(
 1010      booster_real_gripper_probe
 1011      tools/booster_real_gripper_probe.cpp
 1012  )
 1013  
 1014  target_include_directories(
 1015      booster_real_gripper_probe
 1016      PRIVATE
 1017          ${BOOSTER_SDK_ROOT}/include
 1018  )
 1019  
 1020  target_link_libraries(
 1021      booster_real_gripper_probe
 1022      PRIVATE
 1023          booster_t2_core
 1024          ${BOOSTER_SDK_LIBRARY}
 1025          Threads::Threads
 1026          dl
 1027          rt
 1028  )
 1029  
 1030  
 1031  # ============================================================
 1032  # Section 23 - T2 dexterous-hand control
 1033  # ============================================================
 1034  
 1035  add_executable(
 1036      test_dexterous_hand
 1037      tests/test_dexterous_hand.cpp
 1038  )
 1039  
 1040  target_link_libraries(
 1041      test_dexterous_hand
 1042      PRIVATE
 1043          booster_t2_core
 1044  )
 1045  
 1046  add_executable(
 1047      booster_dexterous_hand
 1048      tools/booster_dexterous_hand.cpp
 1049  )
 1050  
 1051  target_link_libraries(
 1052      booster_dexterous_hand
 1053      PRIVATE
 1054          booster_t2_core
 1055  )
 1056  
 1057  add_executable(
 1058      booster_real_dexterous_hand_probe
 1059      tools/booster_real_dexterous_hand_probe.cpp
 1060  )
 1061  
 1062  target_include_directories(
 1063      booster_real_dexterous_hand_probe
 1064      PRIVATE
 1065          ${BOOSTER_SDK_ROOT}/include
 1066  )
 1067  
 1068  target_link_libraries(
 1069      booster_real_dexterous_hand_probe
 1070      PRIVATE
 1071          booster_t2_core
 1072          ${BOOSTER_SDK_LIBRARY}
 1073          Threads::Threads
 1074          dl
 1075          rt
 1076  )
 1077  
 1078  
 1079  # ============================================================
 1080  # Section 24 - extended built-in action capability catalog
 1081  # ============================================================
 1082  
 1083  add_executable(
 1084      test_extended_action_capability
 1085      tests/test_extended_action_capability.cpp
 1086  )
 1087  
 1088  target_link_libraries(
 1089      test_extended_action_capability
 1090      PRIVATE
 1091          booster_t2_core
 1092  )
 1093  
 1094  add_executable(
 1095      booster_extended_action_catalog
 1096      tools/booster_extended_action_catalog.cpp
 1097  )
 1098  
 1099  target_link_libraries(
 1100      booster_extended_action_catalog
 1101      PRIVATE
 1102          booster_t2_core
 1103  )
 1104  
 1105  add_executable(
 1106      booster_real_extended_action_probe
 1107      tools/booster_real_extended_action_probe.cpp
 1108  )
 1109  
 1110  target_include_directories(
 1111      booster_real_extended_action_probe
 1112      PRIVATE
 1113          ${BOOSTER_SDK_ROOT}/include
 1114  )
 1115  
 1116  target_link_libraries(
 1117      booster_real_extended_action_probe
 1118      PRIVATE
 1119          booster_t2_core
 1120          ${BOOSTER_SDK_LIBRARY}
 1121          Threads::Threads
 1122          dl
 1123          rt
 1124  )
 1125  
 1126  
 1127  # ============================================================
 1128  # Section 25 - built-in motion/action validation
 1129  # ============================================================
 1130  
 1131  add_executable(
 1132      test_action_validation
 1133      tests/test_action_validation.cpp
 1134  )
 1135  
 1136  target_link_libraries(
 1137      test_action_validation
 1138      PRIVATE
 1139          booster_t2_core
 1140  )
 1141  
 1142  add_executable(
 1143      booster_action_validator
 1144      tools/booster_action_validator.cpp
 1145  )
 1146  
 1147  target_link_libraries(
 1148      booster_action_validator
 1149      PRIVATE
 1150          booster_t2_core
 1151  )
 1152  
 1153  add_executable(
 1154      booster_real_action_validation_probe
 1155      tools/booster_real_action_validation_probe.cpp
 1156  )
 1157  
 1158  target_include_directories(
 1159      booster_real_action_validation_probe
 1160      PRIVATE
 1161          ${BOOSTER_SDK_ROOT}/include
 1162  )
 1163  
 1164  target_link_libraries(
 1165      booster_real_action_validation_probe
 1166      PRIVATE
 1167          booster_t2_core
 1168          ${BOOSTER_SDK_LIBRARY}
 1169          Threads::Threads
 1170          dl
 1171          rt
 1172  )
 1173  
 1174  
 1175  # ============================================================
 1176  # Section 26 - action / behavior sequencing
 1177  # ============================================================
 1178  
 1179  add_executable(
 1180      test_action_sequence
 1181      tests/test_action_sequence.cpp
 1182  )
 1183  
 1184  target_link_libraries(
 1185      test_action_sequence
 1186      PRIVATE
 1187          booster_t2_core
 1188  )
 1189  
 1190  add_executable(
 1191      booster_action_sequence
 1192      tools/booster_action_sequence.cpp
 1193  )
 1194  
 1195  target_link_libraries(
 1196      booster_action_sequence
 1197      PRIVATE
 1198          booster_t2_core
 1199  )
 1200  
 1201  add_executable(
 1202      booster_real_action_sequence_probe
 1203      tools/booster_real_action_sequence_probe.cpp
 1204  )
 1205  
 1206  target_include_directories(
 1207      booster_real_action_sequence_probe
 1208      PRIVATE
 1209          ${BOOSTER_SDK_ROOT}/include
 1210  )
 1211  
 1212  target_link_libraries(
 1213      booster_real_action_sequence_probe
 1214      PRIVATE
 1215          booster_t2_core
 1216          ${BOOSTER_SDK_LIBRARY}
 1217          Threads::Threads
 1218          dl
 1219          rt
 1220  )
 1221  
 1222  
 1223  # ============================================================
 1224  # Section 27 - custom trained trajectory lifecycle
 1225  # ============================================================
 1226  
 1227  add_executable(
 1228      test_trained_trajectory
 1229      tests/test_trained_trajectory.cpp
 1230  )
 1231  
 1232  target_link_libraries(
 1233      test_trained_trajectory
 1234      PRIVATE
 1235          booster_t2_core
 1236  )
 1237  
 1238  add_executable(
 1239      booster_trained_trajectory
 1240      tools/booster_trained_trajectory.cpp
 1241  )
 1242  
 1243  target_link_libraries(
 1244      booster_trained_trajectory
 1245      PRIVATE
 1246          booster_t2_core
 1247  )
 1248  
 1249  add_executable(
 1250      booster_real_trained_trajectory_probe
 1251      tools/booster_real_trained_trajectory_probe.cpp
 1252  )
 1253  
 1254  target_include_directories(
 1255      booster_real_trained_trajectory_probe
 1256      PRIVATE
 1257          ${BOOSTER_SDK_ROOT}/include
 1258  )
 1259  
 1260  target_link_libraries(
 1261      booster_real_trained_trajectory_probe
 1262      PRIVATE
 1263          booster_t2_core
 1264          ${BOOSTER_SDK_LIBRARY}
 1265          Threads::Threads
 1266          dl
 1267          rt
 1268  )
 1269  
 1270  
 1271  # ============================================================
 1272  # Section 28 - keyboard teleoperation
 1273  # ============================================================
 1274  
 1275  add_executable(
 1276      test_keyboard_teleop
 1277      tests/test_keyboard_teleop.cpp
 1278  )
 1279  
 1280  target_link_libraries(
 1281      test_keyboard_teleop
 1282      PRIVATE
 1283          booster_t2_core
 1284  )
 1285  
 1286  add_executable(
 1287      booster_keyboard_map
 1288      tools/booster_keyboard_map.cpp
 1289  )
 1290  
 1291  target_link_libraries(
 1292      booster_keyboard_map
 1293      PRIVATE
 1294          booster_t2_core
 1295  )
 1296  
 1297  add_executable(
 1298      booster_keyboard_teleop
 1299      tools/booster_keyboard_teleop.cpp
 1300  )
 1301  
 1302  target_link_libraries(
 1303      booster_keyboard_teleop
 1304      PRIVATE
 1305          booster_t2_core
 1306  )
 1307  
 1308  add_executable(
 1309      booster_real_keyboard_teleop_probe
 1310      tools/booster_real_keyboard_teleop_probe.cpp
 1311  )
 1312  
 1313  target_include_directories(
 1314      booster_real_keyboard_teleop_probe
 1315      PRIVATE
 1316          ${BOOSTER_SDK_ROOT}/include
 1317  )
 1318  
 1319  target_link_libraries(
 1320      booster_real_keyboard_teleop_probe
 1321      PRIVATE
 1322          booster_t2_core
 1323          ${BOOSTER_SDK_LIBRARY}
 1324          Threads::Threads
 1325          dl
 1326          rt
 1327  )
 1328  
 1329  
 1330  # ============================================================
 1331  # Section 29 - gamepad teleoperation
 1332  # ============================================================
 1333  
 1334  add_executable(
 1335      test_gamepad_teleop
 1336      tests/test_gamepad_teleop.cpp
 1337  )
 1338  
 1339  target_link_libraries(
 1340      test_gamepad_teleop
 1341      PRIVATE
 1342          booster_t2_core
 1343  )
 1344  
 1345  add_executable(
 1346      booster_gamepad_map
 1347      tools/booster_gamepad_map.cpp
 1348  )
 1349  
 1350  target_link_libraries(
 1351      booster_gamepad_map
 1352      PRIVATE
 1353          booster_t2_core
 1354  )
 1355  
 1356  add_executable(
 1357      booster_gamepad_device_probe
 1358      tools/booster_gamepad_device_probe.cpp
 1359  )
 1360  
 1361  target_link_libraries(
 1362      booster_gamepad_device_probe
 1363      PRIVATE
 1364          booster_t2_core
 1365  )
 1366  
 1367  
 1368  # ============================================================
 1369  # Section 30 - telemetry logger
 1370  # ============================================================
 1371  
 1372  add_executable(
 1373      test_telemetry_logger
 1374      tests/test_telemetry_logger.cpp
 1375  )
 1376  
 1377  target_link_libraries(
 1378      test_telemetry_logger
 1379      PRIVATE
 1380          booster_t2_core
 1381  )
 1382  
 1383  add_executable(
 1384      booster_telemetry_logger
 1385      tools/booster_telemetry_logger.cpp
 1386  )
 1387  
 1388  target_link_libraries(
 1389      booster_telemetry_logger
 1390      PRIVATE
 1391          booster_t2_core
 1392  )
 1393  
 1394  
 1395  add_executable(
 1396      booster_replay
 1397      tools/booster_replay.cpp
 1398  )
 1399  
 1400  target_link_libraries(
 1401      booster_replay
 1402      booster_t2_core
 1403  )
 1404  
 1405  
 1406  
 1407  # ============================================================
 1408  # Section 31 - data replay framework
 1409  # ============================================================
 1410  
 1411  add_executable(
 1412      test_replay_framework
 1413      tests/test_replay_framework.cpp
 1414  )
 1415  
 1416  target_link_libraries(
 1417      test_replay_framework
 1418      PRIVATE
 1419          booster_t2_core
 1420  )
 1421  
 1422  
 1423  # ============================================================
 1424  # Section 32 - application state machine
 1425  # ============================================================
 1426  
 1427  add_executable(
 1428      test_application_state_machine
 1429      tests/test_application_state_machine.cpp
 1430  )
 1431  
 1432  target_link_libraries(
 1433      test_application_state_machine
 1434      PRIVATE
 1435          booster_t2_core
 1436  )
 1437  
 1438  
 1439  add_executable(
 1440      booster_state_machine
 1441      tools/booster_state_machine.cpp
 1442  )
 1443  
 1444  target_link_libraries(
 1445      booster_state_machine
 1446      PRIVATE
 1447          booster_t2_core
 1448  )
 1449  
 1450  
 1451  # ============================================================
 1452  # Section 33 - reusable Booster T2 wrapper
 1453  # ============================================================
 1454  
 1455  add_executable(
 1456      test_booster_t2_wrapper
 1457      tests/test_booster_t2_wrapper.cpp
 1458  )
 1459  
 1460  target_link_libraries(
 1461      test_booster_t2_wrapper
 1462      PRIVATE
 1463          booster_t2_core
 1464  )
 1465  
 1466  
 1467  add_executable(
 1468      booster_wrapper_status
 1469      tools/booster_wrapper_status.cpp
 1470  )
 1471  
 1472  target_link_libraries(
 1473      booster_wrapper_status
 1474      PRIVATE
 1475          booster_t2_core
 1476  )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | cmake_minimum_required(VERSION 3.16) | CMake command / argument | Contributes cmake_minimum_required(VERSION 3.16) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | project( | CMake command / argument | Contributes project( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 4 | booster_t2_project | CMake command / argument | Contributes booster_t2_project to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 5 | VERSION 0.1.0 | CMake command / argument | Contributes VERSION 0.1.0 to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 6 | LANGUAGES CXX | CMake command / argument | Contributes LANGUAGES CXX to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 7 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | set(CMAKE_CXX_STANDARD 17) | CMake command / argument | Contributes set(CMAKE_CXX_STANDARD 17) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 10 | set(CMAKE_CXX_STANDARD_REQUIRED ON) | CMake command / argument | Contributes set(CMAKE_CXX_STANDARD_REQUIRED ON) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | find_package(Threads REQUIRED) | CMake command / argument | Contributes find_package(Threads REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | set( | CMake command / argument | Contributes set( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 15 | BOOSTER_SDK_ROOT | CMake command / argument | Contributes BOOSTER_SDK_ROOT to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 16 | "${CMAKE_CURRENT_SOURCE_DIR}/sdk/booster_robotics_sdk" | CMake command / argument | Contributes "${CMAKE_CURRENT_SOURCE_DIR}/sdk/booster_robotics_sdk" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 17 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/BoosterSdkLibrary.cmake") | CMake command / argument | Contributes include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/BoosterSdkLibrary.cmake") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | add_library( | CMake command / argument | Contributes add_library( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 22 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | src/core/mock_robot.cpp | CMake command / argument | Contributes src/core/mock_robot.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 25 | src/core/booster_sdk_robot.cpp | CMake command / argument | Contributes src/core/booster_sdk_robot.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 26 | src/core/state_store.cpp | CMake command / argument | Contributes src/core/state_store.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 27 | src/core/mock_state_source.cpp | CMake command / argument | Contributes src/core/mock_state_source.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 28 | src/core/health_monitor.cpp | CMake command / argument | Contributes src/core/health_monitor.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 29 | src/core/diagnostics.cpp | CMake command / argument | Contributes src/core/diagnostics.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 30 | src/core/profile.cpp | CMake command / argument | Contributes src/core/profile.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 31 | src/core/config_loader.cpp | CMake command / argument | Contributes src/core/config_loader.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 32 | src/core/application.cpp | CMake command / argument | Contributes src/core/application.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 33 | src/core/discovery.cpp    src/core/mock_discovery.cpp    src/core/booster_discovery.cpp    src/core/discovery_service.cpp    src/core/identity_store.cpp    src/core/discovery_formatter.cpp    src/core/robot_mode_status.cpp    src/core/mock_mode_status_provider.cpp    src/core/mode_status_store.cpp    src/core/mode_status_formatter.cpp    src/core/mode_status_service.cpp    src/core/low_level_state.cpp    src/core/mock_low_level_state_source.cpp    src/core/low_level_state_store.cpp    src/core/low_level_state_monitor.cpp    src/core/low_level_state_formatter.cpp    src/core/low_level_state_service.cpp    src/core/imu_state.cpp    src/core/mock_imu_source.cpp    src/core/imu_store.cpp    src/core/imu_monitor.cpp    src/core/imu_validator.cpp    src/core/imu_formatter.cpp    src/core/imu_service.cpp    src/core/odometry_state.cpp    src/core/mock_odometry_source.cpp    src/core/odometry_store.cpp    src/core/odometry_monitor.cpp    src/core/odometry_validator.cpp    src/core/odometry_continuity.cpp    src/core/odometry_formatter.cpp    src/core/odometry_service.cpp    src/core/remote_controller_state.cpp    src/core/mock_remote_controller_source.cpp    src/core/remote_controller_store.cpp    src/core/remote_controller_monitor.cpp    src/core/remote_controller_validator.cpp    src/core/remote_controller_formatter.cpp    src/core/remote_controller_service.cpp    src/core/posture_control.cpp    src/core/posture_gate.cpp    src/core/mock_posture_controller.cpp    src/core/posture_store.cpp    src/core/posture_formatter.cpp    src/core/posture_service.cpp    src/core/linear_motion.cpp    src/core/linear_motion_gate.cpp    src/core/linear_motion_validator.cpp    src/core/mock_linear_motion_controller.cpp    src/core/linear_motion_store.cpp    src/core/linear_motion_formatter.cpp    src/core/linear_motion_service.cpp    src/core/lateral_motion.cpp    src/core/lateral_motion_gate.cpp    src/core/lateral_motion_validator.cpp    src/core/mock_lateral_motion_controller.cpp    src/core/lateral_motion_store.cpp    src/core/lateral_motion_formatter.cpp    src/core/lateral_motion_service.cpp    src/core/turning_motion.cpp    src/core/turning_motion_gate.cpp    src/core/turning_motion_validator.cpp    src/core/mock_turning_motion_controller.cpp    src/core/turning_motion_store.cpp    src/core/turning_motion_formatter.cpp    src/core/turning_motion_service.cpp    src/core/omni_motion.cpp    src/core/omni_motion_gate.cpp    src/core/omni_motion_validator.cpp    src/core/mock_omni_motion_controller.cpp    src/core/omni_motion_store.cpp    src/core/omni_motion_formatter.cpp    src/core/omni_motion_service.cpp    src/core/locomotion_supervisor.cpp    src/core/locomotion_supervisor_formatter.cpp    src/core/locomotion_watchdog.cpp    src/core/head_control.cpp    src/core/head_control_gate.cpp    src/core/head_control_validator.cpp    src/core/mock_head_controller.cpp    src/core/head_control_store.cpp    src/core/head_control_formatter.cpp    src/core/head_control_service.cpp    src/core/arm_state.cpp    src/core/mock_arm_state_source.cpp    src/core/arm_state_validator.cpp    src/core/arm_state_store.cpp    src/core/arm_state_monitor.cpp    src/core/arm_state_formatter.cpp    src/core/arm_state_service.cpp    src/core/builtin_action.cpp    src/core/builtin_action_gate.cpp    src/core/mock_builtin_action_controller.cpp    src/core/builtin_action_store.cpp    src/core/builtin_action_formatter.cpp    src/core/builtin_action_service.cpp    src/core/end_effector_capability.cpp    src/core/t2_end_effector_capabilities.cpp    src/core/end_effector_guard.cpp    src/core/end_effector_formatter.cpp    src/core/end_effector_service.cpp    src/core/gripper_control.cpp    src/core/gripper_validator.cpp    src/core/gripper_gate.cpp    src/core/mock_gripper_controller.cpp    src/core/gripper_store.cpp    src/core/gripper_formatter.cpp    src/core/gripper_service.cpp    src/core/dexterous_hand.cpp    src/core/dexterous_hand_validator.cpp    src/core/dexterous_hand_gate.cpp    src/core/mock_dexterous_hand_controller.cpp    src/core/dexterous_hand_store.cpp    src/core/dexterous_hand_formatter.cpp    src/core/dexterous_hand_service.cpp    src/core/extended_action_capability.cpp    src/core/extended_action_formatter.cpp    src/core/action_validation.cpp    src/core/action_validator.cpp    src/core/action_validation_store.cpp    src/core/action_validation_formatter.cpp    src/core/action_validation_service.cpp    src/core/action_sequence.cpp    src/core/mock_action_sequence_backend.cpp    src/core/action_sequence_executor.cpp    src/core/action_sequence_store.cpp    src/core/action_sequence_formatter.cpp    src/core/trained_trajectory.cpp    src/core/trained_trajectory_validator.cpp    src/core/mock_trained_trajectory_backend.cpp    src/core/trained_trajectory_service.cpp    src/core/trained_trajectory_formatter.cpp    src/core/keyboard_teleop.cpp    src/core/keyboard_teleop_mapper.cpp    src/core/keyboard_teleop_evaluator.cpp    src/core/keyboard_teleop_formatter.cpp    src/core/gamepad_teleop.cpp    src/core/gamepad_axis.cpp    src/core/gamepad_teleop_mapper.cpp    src/core/gamepad_teleop_evaluator.cpp    src/core/linux_gamepad.cpp    src/core/gamepad_teleop_formatter.cpp    src/core/telemetry_record.cpp    src/core/telemetry_validator.cpp    src/core/telemetry_formatter.cpp    src/core/telemetry_logger.cpp | CMake command / argument | Contributes src/core/discovery.cpp src/core/mock_discovery.cpp src/core/booster_discovery.cpp src/core/discovery_service.cpp src/core/identity_store.cpp src… to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | src/core/replay_data.cpp | CMake command / argument | Contributes src/core/replay_data.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 36 | src/core/replay_loader.cpp | CMake command / argument | Contributes src/core/replay_loader.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 37 | src/core/replay_validator.cpp | CMake command / argument | Contributes src/core/replay_validator.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 38 | src/core/replay_engine.cpp | CMake command / argument | Contributes src/core/replay_engine.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 39 | src/core/replay_formatter.cpp | CMake command / argument | Contributes src/core/replay_formatter.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | src/core/application_state_machine.cpp | CMake command / argument | Contributes src/core/application_state_machine.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 42 | src/core/application_state_formatter.cpp | CMake command / argument | Contributes src/core/application_state_formatter.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | src/core/booster_t2_wrapper.cpp | CMake command / argument | Contributes src/core/booster_t2_wrapper.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 45 | src/core/booster_t2_wrapper_formatter.cpp | CMake command / argument | Contributes src/core/booster_t2_wrapper_formatter.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 46 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 49 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | PUBLIC | CMake command / argument | Contributes PUBLIC to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 52 | ${CMAKE_CURRENT_SOURCE_DIR}/include | CMake command / argument | Contributes ${CMAKE_CURRENT_SOURCE_DIR}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 55 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 59 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 62 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 63 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 64 | ${CMAKE_DL_LIBS} | CMake command / argument | Contributes ${CMAKE_DL_LIBS} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 65 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 66 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 69 | test_mock_robot | CMake command / argument | Contributes test_mock_robot to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 70 | tests/test_mock_robot.cpp | CMake command / argument | Contributes tests/test_mock_robot.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 71 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 74 | test_mock_robot | CMake command / argument | Contributes test_mock_robot to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 77 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 83 | test_health_monitor | CMake command / argument | Contributes test_health_monitor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 84 | tests/test_health_monitor.cpp | CMake command / argument | Contributes tests/test_health_monitor.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 88 | test_health_monitor | CMake command / argument | Contributes test_health_monitor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 89 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 90 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 91 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 94 | test_state_store | CMake command / argument | Contributes test_state_store to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 95 | tests/test_state_store.cpp | CMake command / argument | Contributes tests/test_state_store.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 99 | test_state_store | CMake command / argument | Contributes test_state_store to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 100 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 101 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 105 | test_booster_sdk_robot | CMake command / argument | Contributes test_booster_sdk_robot to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 106 | tests/test_booster_sdk_robot.cpp | CMake command / argument | Contributes tests/test_booster_sdk_robot.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 107 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 110 | test_booster_sdk_robot | CMake command / argument | Contributes test_booster_sdk_robot to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 113 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 118 | test_diagnostics | CMake command / argument | Contributes test_diagnostics to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 119 | tests/test_diagnostics.cpp | CMake command / argument | Contributes tests/test_diagnostics.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 120 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 123 | test_diagnostics | CMake command / argument | Contributes test_diagnostics to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 124 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 125 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 126 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 129 | booster_diagnostics | CMake command / argument | Contributes booster_diagnostics to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 130 | tools/booster_diagnostics.cpp | CMake command / argument | Contributes tools/booster_diagnostics.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 131 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 134 | booster_diagnostics | CMake command / argument | Contributes booster_diagnostics to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 135 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 136 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 137 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 141 | test_config_loader | CMake command / argument | Contributes test_config_loader to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 142 | tests/test_config_loader.cpp | CMake command / argument | Contributes tests/test_config_loader.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 143 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 146 | test_config_loader | CMake command / argument | Contributes test_config_loader to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 147 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 148 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 149 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 152 | booster_profile | CMake command / argument | Contributes booster_profile to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 153 | tools/booster_profile.cpp | CMake command / argument | Contributes tools/booster_profile.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 157 | booster_profile | CMake command / argument | Contributes booster_profile to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 158 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 159 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 160 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 164 | test_application_factory | CMake command / argument | Contributes test_application_factory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 165 | tests/test_application_factory.cpp | CMake command / argument | Contributes tests/test_application_factory.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 166 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 169 | test_application_factory | CMake command / argument | Contributes test_application_factory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 170 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 171 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 175 | booster_app | CMake command / argument | Contributes booster_app to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 176 | tools/booster_app.cpp | CMake command / argument | Contributes tools/booster_app.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 180 | booster_app | CMake command / argument | Contributes booster_app to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 181 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 182 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 183 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 187 | test_discovery_model | CMake command / argument | Contributes test_discovery_model to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 188 | tests/test_discovery_model.cpp | CMake command / argument | Contributes tests/test_discovery_model.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 189 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 192 | test_discovery_model | CMake command / argument | Contributes test_discovery_model to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 193 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 194 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 195 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | # Section 06 - SDK initialization and robot discovery | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 202 | test_discovery | CMake command / argument | Contributes test_discovery to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 203 | tests/test_discovery.cpp | CMake command / argument | Contributes tests/test_discovery.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 204 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 207 | test_discovery | CMake command / argument | Contributes test_discovery to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 208 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 209 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 213 | booster_discover | CMake command / argument | Contributes booster_discover to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 214 | tools/booster_discover.cpp | CMake command / argument | Contributes tools/booster_discover.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 215 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 218 | booster_discover | CMake command / argument | Contributes booster_discover to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 219 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 220 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 221 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 225 | # Section 06-08 ~ 06-11 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | # Real Booster T2 read-only DDS probe | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | # Compile now; execute only with physical T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 231 | booster_real_readonly_probe | CMake command / argument | Contributes booster_real_readonly_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 232 | tools/booster_real_readonly_probe.cpp | CMake command / argument | Contributes tools/booster_real_readonly_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 233 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 236 | booster_real_readonly_probe | CMake command / argument | Contributes booster_real_readonly_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 237 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 238 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 239 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 242 | booster_real_readonly_probe | CMake command / argument | Contributes booster_real_readonly_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 243 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 244 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 245 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 246 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 247 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 248 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 249 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | # Section 07 - Robot mode and status APIs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 257 | test_mode_status | CMake command / argument | Contributes test_mode_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 258 | tests/test_mode_status.cpp | CMake command / argument | Contributes tests/test_mode_status.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 259 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 262 | test_mode_status | CMake command / argument | Contributes test_mode_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 263 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 264 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 265 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 268 | booster_mode_status | CMake command / argument | Contributes booster_mode_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 269 | tools/booster_mode_status.cpp | CMake command / argument | Contributes tools/booster_mode_status.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 270 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 273 | booster_mode_status | CMake command / argument | Contributes booster_mode_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 274 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 275 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 276 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 279 | booster_real_mode_status_probe | CMake command / argument | Contributes booster_real_mode_status_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 280 | tools/booster_real_mode_status_probe.cpp | CMake command / argument | Contributes tools/booster_real_mode_status_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 281 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 284 | booster_real_mode_status_probe | CMake command / argument | Contributes booster_real_mode_status_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 285 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 286 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 287 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 290 | booster_real_mode_status_probe | CMake command / argument | Contributes booster_real_mode_status_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 291 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 292 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 293 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 294 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 295 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 296 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 297 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 301 | # Section 08 - Low-level state monitoring | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 302 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 305 | test_low_level_state | CMake command / argument | Contributes test_low_level_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 306 | tests/test_low_level_state.cpp | CMake command / argument | Contributes tests/test_low_level_state.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 307 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 310 | test_low_level_state | CMake command / argument | Contributes test_low_level_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 311 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 312 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 313 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 316 | booster_low_state | CMake command / argument | Contributes booster_low_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 317 | tools/booster_low_state.cpp | CMake command / argument | Contributes tools/booster_low_state.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 318 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 321 | booster_low_state | CMake command / argument | Contributes booster_low_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 322 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 323 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 324 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 327 | booster_real_low_state_probe | CMake command / argument | Contributes booster_real_low_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 328 | tools/booster_real_low_state_probe.cpp | CMake command / argument | Contributes tools/booster_real_low_state_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 329 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 332 | booster_real_low_state_probe | CMake command / argument | Contributes booster_real_low_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 333 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 334 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 335 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 338 | booster_real_low_state_probe | CMake command / argument | Contributes booster_real_low_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 339 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 340 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 341 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 342 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 343 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 344 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 345 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 349 | # Section 09 - IMU monitoring and validation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 350 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 353 | test_imu | CMake command / argument | Contributes test_imu to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 354 | tests/test_imu.cpp | CMake command / argument | Contributes tests/test_imu.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 355 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 358 | test_imu | CMake command / argument | Contributes test_imu to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 359 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 360 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 361 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 364 | booster_imu | CMake command / argument | Contributes booster_imu to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 365 | tools/booster_imu.cpp | CMake command / argument | Contributes tools/booster_imu.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 366 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 369 | booster_imu | CMake command / argument | Contributes booster_imu to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 370 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 371 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 372 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 375 | booster_real_imu_probe | CMake command / argument | Contributes booster_real_imu_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 376 | tools/booster_real_imu_probe.cpp | CMake command / argument | Contributes tools/booster_real_imu_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 377 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 380 | booster_real_imu_probe | CMake command / argument | Contributes booster_real_imu_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 381 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 382 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 383 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 386 | booster_real_imu_probe | CMake command / argument | Contributes booster_real_imu_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 387 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 388 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 389 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 390 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 391 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 392 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 393 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 397 | # Section 10 - Odometry / pose monitoring | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 398 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 401 | test_odometry | CMake command / argument | Contributes test_odometry to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 402 | tests/test_odometry.cpp | CMake command / argument | Contributes tests/test_odometry.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 403 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 406 | test_odometry | CMake command / argument | Contributes test_odometry to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 407 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 408 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 409 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 412 | booster_odometry | CMake command / argument | Contributes booster_odometry to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 413 | tools/booster_odometry.cpp | CMake command / argument | Contributes tools/booster_odometry.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 414 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 417 | booster_odometry | CMake command / argument | Contributes booster_odometry to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 418 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 419 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 420 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 423 | booster_real_odometry_probe | CMake command / argument | Contributes booster_real_odometry_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 424 | tools/booster_real_odometry_probe.cpp | CMake command / argument | Contributes tools/booster_real_odometry_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 425 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 428 | booster_real_odometry_probe | CMake command / argument | Contributes booster_real_odometry_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 429 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 430 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 431 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 434 | booster_real_odometry_probe | CMake command / argument | Contributes booster_real_odometry_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 435 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 436 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 437 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 438 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 439 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 440 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 441 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 444 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 445 | # Section 11 - Remote controller / gamepad monitoring | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 446 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 447 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 448 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 449 | test_remote_controller | CMake command / argument | Contributes test_remote_controller to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 450 | tests/test_remote_controller.cpp | CMake command / argument | Contributes tests/test_remote_controller.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 451 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 454 | test_remote_controller | CMake command / argument | Contributes test_remote_controller to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 455 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 456 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 457 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 460 | booster_remote_controller | CMake command / argument | Contributes booster_remote_controller to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 461 | tools/booster_remote_controller.cpp | CMake command / argument | Contributes tools/booster_remote_controller.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 462 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 465 | booster_remote_controller | CMake command / argument | Contributes booster_remote_controller to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 466 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 467 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 468 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 469 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 470 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 471 | booster_real_remote_controller_probe | CMake command / argument | Contributes booster_real_remote_controller_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 472 | tools/booster_real_remote_controller_probe.cpp | CMake command / argument | Contributes tools/booster_real_remote_controller_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 473 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 476 | booster_real_remote_controller_probe | CMake command / argument | Contributes booster_real_remote_controller_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 477 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 478 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 479 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 482 | booster_real_remote_controller_probe | CMake command / argument | Contributes booster_real_remote_controller_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 483 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 484 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 485 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 486 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 487 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 488 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 489 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 491 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 492 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 493 | # Section 12 - Standing / posture APIs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 494 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 495 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 496 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 497 | test_posture | CMake command / argument | Contributes test_posture to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 498 | tests/test_posture.cpp | CMake command / argument | Contributes tests/test_posture.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 499 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 500 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 501 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 502 | test_posture | CMake command / argument | Contributes test_posture to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 503 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 504 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 505 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 506 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 507 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 508 | booster_posture | CMake command / argument | Contributes booster_posture to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 509 | tools/booster_posture.cpp | CMake command / argument | Contributes tools/booster_posture.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 510 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 511 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 512 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 513 | booster_posture | CMake command / argument | Contributes booster_posture to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 514 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 515 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 516 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 517 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 518 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 519 | booster_real_posture_probe | CMake command / argument | Contributes booster_real_posture_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 520 | tools/booster_real_posture_probe.cpp | CMake command / argument | Contributes tools/booster_real_posture_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 521 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 522 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 523 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 524 | booster_real_posture_probe | CMake command / argument | Contributes booster_real_posture_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 525 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 526 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 527 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 529 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 530 | booster_real_posture_probe | CMake command / argument | Contributes booster_real_posture_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 531 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 532 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 533 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 534 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 535 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 536 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 537 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 539 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 540 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 541 | # Section 13 - Forward / backward locomotion | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 542 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 543 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 544 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 545 | test_linear_motion | CMake command / argument | Contributes test_linear_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 546 | tests/test_linear_motion.cpp | CMake command / argument | Contributes tests/test_linear_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 547 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 548 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 549 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 550 | test_linear_motion | CMake command / argument | Contributes test_linear_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 551 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 552 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 553 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 556 | booster_linear_motion | CMake command / argument | Contributes booster_linear_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 557 | tools/booster_linear_motion.cpp | CMake command / argument | Contributes tools/booster_linear_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 558 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 559 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 560 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 561 | booster_linear_motion | CMake command / argument | Contributes booster_linear_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 562 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 563 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 564 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 565 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 566 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 567 | booster_real_linear_motion_probe | CMake command / argument | Contributes booster_real_linear_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 568 | tools/booster_real_linear_motion_probe.cpp | CMake command / argument | Contributes tools/booster_real_linear_motion_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 569 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 572 | booster_real_linear_motion_probe | CMake command / argument | Contributes booster_real_linear_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 573 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 574 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 575 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 576 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 577 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 578 | booster_real_linear_motion_probe | CMake command / argument | Contributes booster_real_linear_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 579 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 580 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 581 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 582 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 583 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 584 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 585 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 587 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 588 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 589 | # Section 14 - Lateral locomotion | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 590 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 593 | test_lateral_motion | CMake command / argument | Contributes test_lateral_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 594 | tests/test_lateral_motion.cpp | CMake command / argument | Contributes tests/test_lateral_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 595 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 597 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 598 | test_lateral_motion | CMake command / argument | Contributes test_lateral_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 599 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 600 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 601 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 602 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 603 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 604 | booster_lateral_motion | CMake command / argument | Contributes booster_lateral_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 605 | tools/booster_lateral_motion.cpp | CMake command / argument | Contributes tools/booster_lateral_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 606 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 609 | booster_lateral_motion | CMake command / argument | Contributes booster_lateral_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 610 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 611 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 612 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 613 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 614 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 615 | booster_real_lateral_motion_probe | CMake command / argument | Contributes booster_real_lateral_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 616 | tools/booster_real_lateral_motion_probe.cpp | CMake command / argument | Contributes tools/booster_real_lateral_motion_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 617 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 618 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 619 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 620 | booster_real_lateral_motion_probe | CMake command / argument | Contributes booster_real_lateral_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 621 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 622 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 623 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 624 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 625 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 626 | booster_real_lateral_motion_probe | CMake command / argument | Contributes booster_real_lateral_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 627 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 628 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 629 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 630 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 631 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 632 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 633 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 634 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 635 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 636 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 637 | # Section 15 - Turning / yaw locomotion | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 638 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 639 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 640 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 641 | test_turning_motion | CMake command / argument | Contributes test_turning_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 642 | tests/test_turning_motion.cpp | CMake command / argument | Contributes tests/test_turning_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 643 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 644 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 645 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 646 | test_turning_motion | CMake command / argument | Contributes test_turning_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 647 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 648 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 649 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 652 | booster_turning_motion | CMake command / argument | Contributes booster_turning_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 653 | tools/booster_turning_motion.cpp | CMake command / argument | Contributes tools/booster_turning_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 654 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 657 | booster_turning_motion | CMake command / argument | Contributes booster_turning_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 658 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 659 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 660 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 661 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 662 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 663 | booster_real_turning_motion_probe | CMake command / argument | Contributes booster_real_turning_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 664 | tools/booster_real_turning_motion_probe.cpp | CMake command / argument | Contributes tools/booster_real_turning_motion_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 665 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 666 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 667 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 668 | booster_real_turning_motion_probe | CMake command / argument | Contributes booster_real_turning_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 669 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 670 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 671 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 672 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 673 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 674 | booster_real_turning_motion_probe | CMake command / argument | Contributes booster_real_turning_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 675 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 676 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 677 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 678 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 679 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 680 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 681 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 682 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 683 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 684 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 685 | # Section 16 - Omnidirectional locomotion | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 686 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 687 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 688 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 689 | test_omni_motion | CMake command / argument | Contributes test_omni_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 690 | tests/test_omni_motion.cpp | CMake command / argument | Contributes tests/test_omni_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 691 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 693 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 694 | test_omni_motion | CMake command / argument | Contributes test_omni_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 695 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 696 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 697 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 698 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 699 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 700 | booster_omni_motion | CMake command / argument | Contributes booster_omni_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 701 | tools/booster_omni_motion.cpp | CMake command / argument | Contributes tools/booster_omni_motion.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 702 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 703 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 704 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 705 | booster_omni_motion | CMake command / argument | Contributes booster_omni_motion to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 706 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 707 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 708 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 709 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 710 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 711 | booster_real_omni_motion_probe | CMake command / argument | Contributes booster_real_omni_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 712 | tools/booster_real_omni_motion_probe.cpp | CMake command / argument | Contributes tools/booster_real_omni_motion_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 713 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 714 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 715 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 716 | booster_real_omni_motion_probe | CMake command / argument | Contributes booster_real_omni_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 717 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 718 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 719 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 720 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 721 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 722 | booster_real_omni_motion_probe | CMake command / argument | Contributes booster_real_omni_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 723 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 724 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 725 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 726 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 727 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 728 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 729 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 730 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 731 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 732 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 733 | # Section 17 - Locomotion command supervisory gating | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 734 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 735 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 736 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 737 | test_locomotion_supervisor | CMake command / argument | Contributes test_locomotion_supervisor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 738 | tests/test_locomotion_supervisor.cpp | CMake command / argument | Contributes tests/test_locomotion_supervisor.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 739 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 740 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 741 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 742 | test_locomotion_supervisor | CMake command / argument | Contributes test_locomotion_supervisor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 743 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 744 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 745 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 746 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 747 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 748 | test_speed_limits | CMake command / argument | Contributes test_speed_limits to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 749 | tests/test_speed_limits.cpp | CMake command / argument | Contributes tests/test_speed_limits.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 750 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 751 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 752 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 753 | test_speed_limits | CMake command / argument | Contributes test_speed_limits to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 754 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 755 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 756 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 757 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 758 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 759 | booster_locomotion_supervisor | CMake command / argument | Contributes booster_locomotion_supervisor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 760 | tools/booster_locomotion_supervisor.cpp | CMake command / argument | Contributes tools/booster_locomotion_supervisor.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 761 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 762 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 763 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 764 | booster_locomotion_supervisor | CMake command / argument | Contributes booster_locomotion_supervisor to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 765 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 766 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 767 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 768 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 769 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 770 | booster_real_supervised_motion_probe | CMake command / argument | Contributes booster_real_supervised_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 771 | tools/booster_real_supervised_motion_probe.cpp | CMake command / argument | Contributes tools/booster_real_supervised_motion_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 772 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 773 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 774 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 775 | booster_real_supervised_motion_probe | CMake command / argument | Contributes booster_real_supervised_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 776 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 777 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 778 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 779 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 780 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 781 | booster_real_supervised_motion_probe | CMake command / argument | Contributes booster_real_supervised_motion_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 782 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 783 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 784 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 785 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 786 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 787 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 788 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 789 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 790 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 791 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 792 | # Section 18 - Head control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 793 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 794 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 795 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 796 | test_head_control | CMake command / argument | Contributes test_head_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 797 | tests/test_head_control.cpp | CMake command / argument | Contributes tests/test_head_control.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 798 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 799 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 800 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 801 | test_head_control | CMake command / argument | Contributes test_head_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 802 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 803 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 804 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 805 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 806 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 807 | booster_head_control | CMake command / argument | Contributes booster_head_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 808 | tools/booster_head_control.cpp | CMake command / argument | Contributes tools/booster_head_control.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 809 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 810 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 811 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 812 | booster_head_control | CMake command / argument | Contributes booster_head_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 813 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 814 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 815 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 816 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 817 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 818 | booster_real_head_control_probe | CMake command / argument | Contributes booster_real_head_control_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 819 | tools/booster_real_head_control_probe.cpp | CMake command / argument | Contributes tools/booster_real_head_control_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 820 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 821 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 822 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 823 | booster_real_head_control_probe | CMake command / argument | Contributes booster_real_head_control_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 824 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 825 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 826 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 827 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 828 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 829 | booster_real_head_control_probe | CMake command / argument | Contributes booster_real_head_control_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 830 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 831 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 832 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 833 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 834 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 835 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 836 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 837 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 838 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 839 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 840 | # Section 19 - Read-only T2 arm state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 841 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 842 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 843 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 844 | test_arm_state | CMake command / argument | Contributes test_arm_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 845 | tests/test_arm_state.cpp | CMake command / argument | Contributes tests/test_arm_state.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 846 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 847 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 848 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 849 | test_arm_state | CMake command / argument | Contributes test_arm_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 850 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 851 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 852 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 853 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 854 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 855 | booster_arm_state | CMake command / argument | Contributes booster_arm_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 856 | tools/booster_arm_state.cpp | CMake command / argument | Contributes tools/booster_arm_state.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 857 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 858 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 859 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 860 | booster_arm_state | CMake command / argument | Contributes booster_arm_state to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 861 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 862 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 863 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 864 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 865 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 866 | booster_real_arm_state_probe | CMake command / argument | Contributes booster_real_arm_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 867 | tools/booster_real_arm_state_probe.cpp | CMake command / argument | Contributes tools/booster_real_arm_state_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 868 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 869 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 870 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 871 | booster_real_arm_state_probe | CMake command / argument | Contributes booster_real_arm_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 872 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 873 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 874 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 875 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 876 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 877 | booster_real_arm_state_probe | CMake command / argument | Contributes booster_real_arm_state_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 878 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 879 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 880 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 881 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 882 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 883 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 884 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 885 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 886 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 887 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 888 | # Section 20 - Official T2 built-in upper-body actions | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 889 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 890 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 891 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 892 | test_builtin_action | CMake command / argument | Contributes test_builtin_action to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 893 | tests/test_builtin_action.cpp | CMake command / argument | Contributes tests/test_builtin_action.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 894 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 895 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 896 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 897 | test_builtin_action | CMake command / argument | Contributes test_builtin_action to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 898 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 899 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 900 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 901 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 902 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 903 | booster_builtin_action | CMake command / argument | Contributes booster_builtin_action to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 904 | tools/booster_builtin_action.cpp | CMake command / argument | Contributes tools/booster_builtin_action.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 905 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 906 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 907 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 908 | booster_builtin_action | CMake command / argument | Contributes booster_builtin_action to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 909 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 910 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 911 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 912 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 913 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 914 | booster_real_builtin_action_probe | CMake command / argument | Contributes booster_real_builtin_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 915 | tools/booster_real_builtin_action_probe.cpp | CMake command / argument | Contributes tools/booster_real_builtin_action_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 916 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 917 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 918 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 919 | booster_real_builtin_action_probe | CMake command / argument | Contributes booster_real_builtin_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 920 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 921 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 922 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 923 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 924 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 925 | booster_real_builtin_action_probe | CMake command / argument | Contributes booster_real_builtin_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 926 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 927 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 928 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 929 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 930 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 931 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 932 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 933 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 934 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 935 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 936 | # Section 21 - T2 end-effector capability guard | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 937 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 938 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 939 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 940 | test_end_effector_capability | CMake command / argument | Contributes test_end_effector_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 941 | tests/test_end_effector_capability.cpp | CMake command / argument | Contributes tests/test_end_effector_capability.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 942 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 943 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 944 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 945 | test_end_effector_capability | CMake command / argument | Contributes test_end_effector_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 946 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 947 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 948 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 949 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 950 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 951 | booster_end_effector_capability | CMake command / argument | Contributes booster_end_effector_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 952 | tools/booster_end_effector_capability.cpp | CMake command / argument | Contributes tools/booster_end_effector_capability.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 953 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 954 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 955 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 956 | booster_end_effector_capability | CMake command / argument | Contributes booster_end_effector_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 957 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 958 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 959 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 960 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 961 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 962 | booster_real_end_effector_probe | CMake command / argument | Contributes booster_real_end_effector_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 963 | tools/booster_real_end_effector_probe.cpp | CMake command / argument | Contributes tools/booster_real_end_effector_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 964 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 965 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 966 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 967 | booster_real_end_effector_probe | CMake command / argument | Contributes booster_real_end_effector_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 968 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 969 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 970 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 971 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 972 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 973 | booster_real_end_effector_probe | CMake command / argument | Contributes booster_real_end_effector_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 974 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 975 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 976 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 977 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 978 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 979 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 980 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 981 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 982 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 983 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 984 | # Section 22 - T2 gripper control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 985 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 986 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 987 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 988 | test_gripper_control | CMake command / argument | Contributes test_gripper_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 989 | tests/test_gripper_control.cpp | CMake command / argument | Contributes tests/test_gripper_control.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 990 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 991 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 992 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 993 | test_gripper_control | CMake command / argument | Contributes test_gripper_control to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 994 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 995 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 996 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 997 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 998 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 999 | booster_gripper | CMake command / argument | Contributes booster_gripper to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1000 | tools/booster_gripper.cpp | CMake command / argument | Contributes tools/booster_gripper.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1001 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1002 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1003 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1004 | booster_gripper | CMake command / argument | Contributes booster_gripper to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1005 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1006 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1007 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1008 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1009 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1010 | booster_real_gripper_probe | CMake command / argument | Contributes booster_real_gripper_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1011 | tools/booster_real_gripper_probe.cpp | CMake command / argument | Contributes tools/booster_real_gripper_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1012 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1013 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1014 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1015 | booster_real_gripper_probe | CMake command / argument | Contributes booster_real_gripper_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1016 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1017 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1018 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1019 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1020 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1021 | booster_real_gripper_probe | CMake command / argument | Contributes booster_real_gripper_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1022 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1023 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1024 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1025 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1026 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1027 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1028 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1029 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1030 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1031 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1032 | # Section 23 - T2 dexterous-hand control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1033 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1034 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1035 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1036 | test_dexterous_hand | CMake command / argument | Contributes test_dexterous_hand to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1037 | tests/test_dexterous_hand.cpp | CMake command / argument | Contributes tests/test_dexterous_hand.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1038 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1039 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1040 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1041 | test_dexterous_hand | CMake command / argument | Contributes test_dexterous_hand to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1042 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1043 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1044 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1045 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1046 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1047 | booster_dexterous_hand | CMake command / argument | Contributes booster_dexterous_hand to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1048 | tools/booster_dexterous_hand.cpp | CMake command / argument | Contributes tools/booster_dexterous_hand.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1049 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1050 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1051 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1052 | booster_dexterous_hand | CMake command / argument | Contributes booster_dexterous_hand to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1053 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1054 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1055 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1056 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1057 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1058 | booster_real_dexterous_hand_probe | CMake command / argument | Contributes booster_real_dexterous_hand_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1059 | tools/booster_real_dexterous_hand_probe.cpp | CMake command / argument | Contributes tools/booster_real_dexterous_hand_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1060 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1061 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1062 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1063 | booster_real_dexterous_hand_probe | CMake command / argument | Contributes booster_real_dexterous_hand_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1064 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1065 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1066 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1067 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1068 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1069 | booster_real_dexterous_hand_probe | CMake command / argument | Contributes booster_real_dexterous_hand_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1070 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1071 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1072 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1073 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1074 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1075 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1076 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1077 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1078 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1079 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1080 | # Section 24 - extended built-in action capability catalog | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1081 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1082 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1083 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1084 | test_extended_action_capability | CMake command / argument | Contributes test_extended_action_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1085 | tests/test_extended_action_capability.cpp | CMake command / argument | Contributes tests/test_extended_action_capability.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1086 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1087 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1088 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1089 | test_extended_action_capability | CMake command / argument | Contributes test_extended_action_capability to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1090 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1091 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1092 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1093 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1094 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1095 | booster_extended_action_catalog | CMake command / argument | Contributes booster_extended_action_catalog to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1096 | tools/booster_extended_action_catalog.cpp | CMake command / argument | Contributes tools/booster_extended_action_catalog.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1097 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1098 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1099 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1100 | booster_extended_action_catalog | CMake command / argument | Contributes booster_extended_action_catalog to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1101 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1102 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1103 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1105 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1106 | booster_real_extended_action_probe | CMake command / argument | Contributes booster_real_extended_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1107 | tools/booster_real_extended_action_probe.cpp | CMake command / argument | Contributes tools/booster_real_extended_action_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1108 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1110 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1111 | booster_real_extended_action_probe | CMake command / argument | Contributes booster_real_extended_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1112 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1113 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1116 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1117 | booster_real_extended_action_probe | CMake command / argument | Contributes booster_real_extended_action_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1118 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1119 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1120 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1121 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1122 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1123 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1124 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1127 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1128 | # Section 25 - built-in motion/action validation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1129 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1131 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1132 | test_action_validation | CMake command / argument | Contributes test_action_validation to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1133 | tests/test_action_validation.cpp | CMake command / argument | Contributes tests/test_action_validation.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1134 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1136 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1137 | test_action_validation | CMake command / argument | Contributes test_action_validation to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1138 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1139 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1140 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1142 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1143 | booster_action_validator | CMake command / argument | Contributes booster_action_validator to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1144 | tools/booster_action_validator.cpp | CMake command / argument | Contributes tools/booster_action_validator.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1145 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1147 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1148 | booster_action_validator | CMake command / argument | Contributes booster_action_validator to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1149 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1150 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1151 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1153 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1154 | booster_real_action_validation_probe | CMake command / argument | Contributes booster_real_action_validation_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1155 | tools/booster_real_action_validation_probe.cpp | CMake command / argument | Contributes tools/booster_real_action_validation_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1156 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1158 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1159 | booster_real_action_validation_probe | CMake command / argument | Contributes booster_real_action_validation_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1160 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1161 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1162 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1164 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1165 | booster_real_action_validation_probe | CMake command / argument | Contributes booster_real_action_validation_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1166 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1167 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1168 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1169 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1170 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1171 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1175 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1176 | # Section 26 - action / behavior sequencing | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1177 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1179 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1180 | test_action_sequence | CMake command / argument | Contributes test_action_sequence to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1181 | tests/test_action_sequence.cpp | CMake command / argument | Contributes tests/test_action_sequence.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1182 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1184 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1185 | test_action_sequence | CMake command / argument | Contributes test_action_sequence to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1186 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1187 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1188 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1190 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1191 | booster_action_sequence | CMake command / argument | Contributes booster_action_sequence to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1192 | tools/booster_action_sequence.cpp | CMake command / argument | Contributes tools/booster_action_sequence.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1193 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1195 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1196 | booster_action_sequence | CMake command / argument | Contributes booster_action_sequence to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1197 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1198 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1199 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1201 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1202 | booster_real_action_sequence_probe | CMake command / argument | Contributes booster_real_action_sequence_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1203 | tools/booster_real_action_sequence_probe.cpp | CMake command / argument | Contributes tools/booster_real_action_sequence_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1204 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1206 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1207 | booster_real_action_sequence_probe | CMake command / argument | Contributes booster_real_action_sequence_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1208 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1209 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1212 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1213 | booster_real_action_sequence_probe | CMake command / argument | Contributes booster_real_action_sequence_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1214 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1215 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1216 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1217 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1218 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1219 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1220 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1223 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1224 | # Section 27 - custom trained trajectory lifecycle | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1225 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1227 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1228 | test_trained_trajectory | CMake command / argument | Contributes test_trained_trajectory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1229 | tests/test_trained_trajectory.cpp | CMake command / argument | Contributes tests/test_trained_trajectory.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1230 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1232 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1233 | test_trained_trajectory | CMake command / argument | Contributes test_trained_trajectory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1234 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1235 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1236 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1238 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1239 | booster_trained_trajectory | CMake command / argument | Contributes booster_trained_trajectory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1240 | tools/booster_trained_trajectory.cpp | CMake command / argument | Contributes tools/booster_trained_trajectory.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1241 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1243 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1244 | booster_trained_trajectory | CMake command / argument | Contributes booster_trained_trajectory to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1245 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1246 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1247 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1249 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1250 | booster_real_trained_trajectory_probe | CMake command / argument | Contributes booster_real_trained_trajectory_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1251 | tools/booster_real_trained_trajectory_probe.cpp | CMake command / argument | Contributes tools/booster_real_trained_trajectory_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1252 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1254 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1255 | booster_real_trained_trajectory_probe | CMake command / argument | Contributes booster_real_trained_trajectory_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1256 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1257 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1258 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1260 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1261 | booster_real_trained_trajectory_probe | CMake command / argument | Contributes booster_real_trained_trajectory_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1262 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1263 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1264 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1265 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1266 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1267 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1268 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1271 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1272 | # Section 28 - keyboard teleoperation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1273 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1275 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1276 | test_keyboard_teleop | CMake command / argument | Contributes test_keyboard_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1277 | tests/test_keyboard_teleop.cpp | CMake command / argument | Contributes tests/test_keyboard_teleop.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1278 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1280 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1281 | test_keyboard_teleop | CMake command / argument | Contributes test_keyboard_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1282 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1283 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1284 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1286 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1287 | booster_keyboard_map | CMake command / argument | Contributes booster_keyboard_map to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1288 | tools/booster_keyboard_map.cpp | CMake command / argument | Contributes tools/booster_keyboard_map.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1291 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1292 | booster_keyboard_map | CMake command / argument | Contributes booster_keyboard_map to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1293 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1294 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1295 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1297 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1298 | booster_keyboard_teleop | CMake command / argument | Contributes booster_keyboard_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1299 | tools/booster_keyboard_teleop.cpp | CMake command / argument | Contributes tools/booster_keyboard_teleop.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1300 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1302 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1303 | booster_keyboard_teleop | CMake command / argument | Contributes booster_keyboard_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1304 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1305 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1306 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1308 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1309 | booster_real_keyboard_teleop_probe | CMake command / argument | Contributes booster_real_keyboard_teleop_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1310 | tools/booster_real_keyboard_teleop_probe.cpp | CMake command / argument | Contributes tools/booster_real_keyboard_teleop_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1311 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1313 | target_include_directories( | CMake command / argument | Contributes target_include_directories( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1314 | booster_real_keyboard_teleop_probe | CMake command / argument | Contributes booster_real_keyboard_teleop_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1315 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1316 | ${BOOSTER_SDK_ROOT}/include | CMake command / argument | Contributes ${BOOSTER_SDK_ROOT}/include to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1317 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1319 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1320 | booster_real_keyboard_teleop_probe | CMake command / argument | Contributes booster_real_keyboard_teleop_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1321 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1322 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1323 | ${BOOSTER_SDK_LIBRARY} | CMake command / argument | Contributes ${BOOSTER_SDK_LIBRARY} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1324 | Threads::Threads | CMake command / argument | Contributes Threads::Threads to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1325 | dl | CMake command / argument | Contributes dl to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1326 | rt | CMake command / argument | Contributes rt to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1327 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1330 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1331 | # Section 29 - gamepad teleoperation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1332 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1334 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1335 | test_gamepad_teleop | CMake command / argument | Contributes test_gamepad_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1336 | tests/test_gamepad_teleop.cpp | CMake command / argument | Contributes tests/test_gamepad_teleop.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1337 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1339 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1340 | test_gamepad_teleop | CMake command / argument | Contributes test_gamepad_teleop to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1341 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1342 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1343 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1345 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1346 | booster_gamepad_map | CMake command / argument | Contributes booster_gamepad_map to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1347 | tools/booster_gamepad_map.cpp | CMake command / argument | Contributes tools/booster_gamepad_map.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1348 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1350 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1351 | booster_gamepad_map | CMake command / argument | Contributes booster_gamepad_map to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1352 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1353 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1354 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1356 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1357 | booster_gamepad_device_probe | CMake command / argument | Contributes booster_gamepad_device_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1358 | tools/booster_gamepad_device_probe.cpp | CMake command / argument | Contributes tools/booster_gamepad_device_probe.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1359 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1361 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1362 | booster_gamepad_device_probe | CMake command / argument | Contributes booster_gamepad_device_probe to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1363 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1364 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1365 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1368 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1369 | # Section 30 - telemetry logger | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1370 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1372 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1373 | test_telemetry_logger | CMake command / argument | Contributes test_telemetry_logger to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1374 | tests/test_telemetry_logger.cpp | CMake command / argument | Contributes tests/test_telemetry_logger.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1375 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1377 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1378 | test_telemetry_logger | CMake command / argument | Contributes test_telemetry_logger to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1379 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1380 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1381 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1383 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1384 | booster_telemetry_logger | CMake command / argument | Contributes booster_telemetry_logger to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1385 | tools/booster_telemetry_logger.cpp | CMake command / argument | Contributes tools/booster_telemetry_logger.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1386 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1388 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1389 | booster_telemetry_logger | CMake command / argument | Contributes booster_telemetry_logger to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1390 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1391 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1392 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1395 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1396 | booster_replay | CMake command / argument | Contributes booster_replay to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1397 | tools/booster_replay.cpp | CMake command / argument | Contributes tools/booster_replay.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1398 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1400 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1401 | booster_replay | CMake command / argument | Contributes booster_replay to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1402 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1403 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1407 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1408 | # Section 31 - data replay framework | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1409 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1411 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1412 | test_replay_framework | CMake command / argument | Contributes test_replay_framework to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1413 | tests/test_replay_framework.cpp | CMake command / argument | Contributes tests/test_replay_framework.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1414 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1416 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1417 | test_replay_framework | CMake command / argument | Contributes test_replay_framework to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1418 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1419 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1420 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1423 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1424 | # Section 32 - application state machine | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1425 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1427 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1428 | test_application_state_machine | CMake command / argument | Contributes test_application_state_machine to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1429 | tests/test_application_state_machine.cpp | CMake command / argument | Contributes tests/test_application_state_machine.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1430 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1432 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1433 | test_application_state_machine | CMake command / argument | Contributes test_application_state_machine to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1434 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1435 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1436 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1438 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1439 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1440 | booster_state_machine | CMake command / argument | Contributes booster_state_machine to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1441 | tools/booster_state_machine.cpp | CMake command / argument | Contributes tools/booster_state_machine.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1442 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1443 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1444 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1445 | booster_state_machine | CMake command / argument | Contributes booster_state_machine to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1446 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1447 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1448 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1451 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1452 | # Section 33 - reusable Booster T2 wrapper | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1453 | # ============================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1454 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1455 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1456 | test_booster_t2_wrapper | CMake command / argument | Contributes test_booster_t2_wrapper to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1457 | tests/test_booster_t2_wrapper.cpp | CMake command / argument | Contributes tests/test_booster_t2_wrapper.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1458 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1459 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1460 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1461 | test_booster_t2_wrapper | CMake command / argument | Contributes test_booster_t2_wrapper to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1462 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1463 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1464 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1467 | add_executable( | CMake command / argument | Contributes add_executable( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1468 | booster_wrapper_status | CMake command / argument | Contributes booster_wrapper_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1469 | tools/booster_wrapper_status.cpp | CMake command / argument | Contributes tools/booster_wrapper_status.cpp to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1470 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1472 | target_link_libraries( | CMake command / argument | Contributes target_link_libraries( to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1473 | booster_wrapper_status | CMake command / argument | Contributes booster_wrapper_status to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1474 | PRIVATE | CMake command / argument | Contributes PRIVATE to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1475 | booster_t2_core | CMake command / argument | Contributes booster_t2_core to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 1476 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |


### Source group assets

<a id="f-f78f52c26b6313"></a>

#### 10.203 Booster_T2/assets/booster_assets/.gitignore

- Package and format — · text · mode depends on caller. 52 lines.
- Role .gitignore — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  # Operating System Files
    2  .DS_Store
    3  .DS_Store?
    4  ._*
    5  .Spotlight-V100
    6  .Trashes
    7  ehthumbs.db
    8  Thumbs.db
    9  
   10  # IDE and Editor Files
   11  .idea/
   12  .vscode/
   13  *.swp
   14  *.swo
   15  *~
   16  
   17  # Backup Files
   18  *.bak
   19  *.backup
   20  *.tmp
   21  
   22  # Build and Generated Files
   23  build/
   24  dist/
   25  *.pyc
   26  __pycache__/
   27  
   28  # Simulation and Visualization Generated Files
   29  *.gz
   30  *.log
   31  *.dat
   32  *.npz
   33  *.pt
   34  
   35  # CAD and Mesh Backup Files
   36  *.stl.bak
   37  *.obj.bak
   38  *.dae.bak
   39  *.blend1
   40  *.blend2
   41  
   42  # Environment and Dependencies
   43  venv/
   44  env/
   45  .env
   46  node_modules/
   47  
   48  # Debug Files
   49  debug/
   50  *.debug
   51  
   52  *.egg-info/
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # Operating System Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | .DS_Store | Statement / continuation | Contributes .DS_Store to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | .DS_Store? | Statement / continuation | Contributes .DS_Store? to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ._* | Statement / continuation | Contributes ._* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | .Spotlight-V100 | Statement / continuation | Contributes .Spotlight-V100 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | .Trashes | Statement / continuation | Contributes .Trashes to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ehthumbs.db | Statement / continuation | Contributes ehthumbs.db to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | Thumbs.db | Statement / continuation | Contributes Thumbs.db to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | # IDE and Editor Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | .idea/ | Statement / continuation | Contributes .idea/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | .vscode/ | Statement / continuation | Contributes .vscode/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | *.swp | Statement / continuation | Contributes *.swp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | *.swo | Statement / continuation | Contributes *.swo to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | *~ | Statement / continuation | Contributes *~ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | # Backup Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | *.bak | Statement / continuation | Contributes *.bak to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | *.backup | Statement / continuation | Contributes *.backup to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | *.tmp | Statement / continuation | Contributes *.tmp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | # Build and Generated Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | build/ | Statement / continuation | Contributes build/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | dist/ | Statement / continuation | Contributes dist/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | *.pyc | Statement / continuation | Contributes *.pyc to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | __pycache__/ | Statement / continuation | Contributes __pycache__/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | # Simulation and Visualization Generated Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | *.gz | Statement / continuation | Contributes *.gz to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | *.log | Statement / continuation | Contributes *.log to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | *.dat | Statement / continuation | Contributes *.dat to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | *.npz | Statement / continuation | Contributes *.npz to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | *.pt | Statement / continuation | Contributes *.pt to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # CAD and Mesh Backup Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | *.stl.bak | Statement / continuation | Contributes *.stl.bak to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | *.obj.bak | Statement / continuation | Contributes *.obj.bak to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | *.dae.bak | Statement / continuation | Contributes *.dae.bak to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | *.blend1 | Statement / continuation | Contributes *.blend1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | *.blend2 | Statement / continuation | Contributes *.blend2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | # Environment and Dependencies | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | venv/ | Statement / continuation | Contributes venv/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | env/ | Statement / continuation | Contributes env/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | .env | Statement / continuation | Contributes .env to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | node_modules/ | Statement / continuation | Contributes node_modules/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | # Debug Files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | debug/ | Statement / continuation | Contributes debug/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | *.debug | Statement / continuation | Contributes *.debug to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | *.egg-info/ | Statement / continuation | Contributes *.egg-info/ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

