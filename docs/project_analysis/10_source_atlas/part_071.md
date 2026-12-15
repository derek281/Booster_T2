# Source atlas · Part 71

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_070.md) · [Next part](part_072.md)

<a id="f-c3ce35e45b8037"></a>

#### 10.752 Booster_T2/docs/section05/b1_loco_example_client.txt

- Package and format — · text · mode depends on caller. 460 lines.
- Role b1 loco example client — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #include <booster/robot/b1/b1_loco_client.hpp>
    2  
    3  #include <chrono>
    4  #include <iostream>
    5  #include <thread>
    6  
    7  void HandRock(booster::robot::b1::B1LocoClient &client) {
    8      std::vector<booster::robot::b1::DexterousFingerParameter> finger_params;
    9      booster::robot::b1::DexterousFingerParameter finger0_param;
   10      finger0_param.seq_ = 0;
   11      finger0_param.angle_ = 0;
   12      finger0_param.force_ = 200;
   13      finger0_param.speed_ = 800;
   14      finger_params.push_back(finger0_param);
   15  
   16      booster::robot::b1::DexterousFingerParameter finger1_param;
   17      finger1_param.seq_ = 1;
   18      finger1_param.angle_ = 0;
   19      finger1_param.force_ = 200;
   20      finger1_param.speed_ = 800;
   21      finger_params.push_back(finger1_param);
   22  
   23      booster::robot::b1::DexterousFingerParameter finger2_param;
   24      finger2_param.seq_ = 2;
   25      finger2_param.angle_ = 0;
   26      finger2_param.force_ = 200;
   27      finger2_param.speed_ = 800;
   28      finger_params.push_back(finger2_param);
   29  
   30      booster::robot::b1::DexterousFingerParameter finger3_param;
   31      finger3_param.seq_ = 3;
   32      finger3_param.angle_ = 0;
   33      finger3_param.force_ = 200;
   34      finger3_param.speed_ = 800;
   35      finger_params.push_back(finger3_param);
   36  
   37      booster::robot::b1::DexterousFingerParameter finger4_param;
   38      finger4_param.seq_ = 4;
   39      finger4_param.angle_ = 0;
   40      finger4_param.force_ = 200;
   41      finger4_param.speed_ = 800;
   42      finger_params.push_back(finger4_param);
   43  
   44      int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
   45      if (res != 0) {
   46          std::cout << "Rock hand failed: error = " << res << std::endl;
   47      }
   48  
   49      std::this_thread::sleep_for(std::chrono::milliseconds(200));
   50  
   51      booster::robot::b1::DexterousFingerParameter finger5_param;
   52      finger5_param.seq_ = 5;
   53      finger5_param.angle_ = 0;
   54      finger5_param.force_ = 200;
   55      finger5_param.speed_ = 800;
   56      finger_params.push_back(finger5_param);
   57  
   58      res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
   59      if (res != 0) {
   60          std::cout << "Rock hand thumb failed: error = " << res << std::endl;
   61      }
   62  }
   63  
   64  void HandScissor(booster::robot::b1::B1LocoClient &client) {
   65      std::vector<booster::robot::b1::DexterousFingerParameter> finger_params;
   66      booster::robot::b1::DexterousFingerParameter finger0_param;
   67      finger0_param.seq_ = 0;
   68      finger0_param.angle_ = 0;
   69      finger0_param.force_ = 200;
   70      finger0_param.speed_ = 800;
   71      finger_params.push_back(finger0_param);
   72  
   73      booster::robot::b1::DexterousFingerParameter finger1_param;
   74      finger1_param.seq_ = 1;
   75      finger1_param.angle_ = 0;
   76      finger1_param.force_ = 200;
   77      finger1_param.speed_ = 800;
   78      finger_params.push_back(finger1_param);
   79  
   80      booster::robot::b1::DexterousFingerParameter finger2_param;
   81      finger2_param.seq_ = 2;
   82      finger2_param.angle_ = 1000;
   83      finger2_param.force_ = 200;
   84      finger2_param.speed_ = 800;
   85      finger_params.push_back(finger2_param);
   86  
   87      booster::robot::b1::DexterousFingerParameter finger3_param;
   88      finger3_param.seq_ = 3;
   89      finger3_param.angle_ = 1000;
   90      finger3_param.force_ = 200;
   91      finger3_param.speed_ = 800;
   92      finger_params.push_back(finger3_param);
   93  
   94      booster::robot::b1::DexterousFingerParameter finger4_param;
   95      finger4_param.seq_ = 4;
   96      finger4_param.angle_ = 0;
   97      finger4_param.force_ = 200;
   98      finger4_param.speed_ = 800;
   99      finger_params.push_back(finger4_param);
  100  
  101      booster::robot::b1::DexterousFingerParameter finger5_param;
  102      finger5_param.seq_ = 5;
  103      finger5_param.angle_ = 0;
  104      finger5_param.force_ = 200;
  105      finger5_param.speed_ = 800;
  106      finger_params.push_back(finger5_param);
  107  
  108      int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
  109      if (res != 0) {
  110          std::cout << "Scissor hand failed: error = " << res << std::endl;
  111      }
  112  }
  113  
  114  void HandPaper(booster::robot::b1::B1LocoClient &client) {
  115      std::vector<booster::robot::b1::DexterousFingerParameter> finger_params;
  116      booster::robot::b1::DexterousFingerParameter finger0_param;
  117      finger0_param.seq_ = 0;
  118      finger0_param.angle_ = 1000;
  119      finger0_param.force_ = 200;
  120      finger0_param.speed_ = 800;
  121      finger_params.push_back(finger0_param);
  122  
  123      booster::robot::b1::DexterousFingerParameter finger1_param;
  124      finger1_param.seq_ = 1;
  125      finger1_param.angle_ = 1000;
  126      finger1_param.force_ = 200;
  127      finger1_param.speed_ = 800;
  128      finger_params.push_back(finger1_param);
  129  
  130      booster::robot::b1::DexterousFingerParameter finger2_param;
  131      finger2_param.seq_ = 2;
  132      finger2_param.angle_ = 1000;
  133      finger2_param.force_ = 200;
  134      finger2_param.speed_ = 800;
  135      finger_params.push_back(finger2_param);
  136  
  137      booster::robot::b1::DexterousFingerParameter finger3_param;
  138      finger3_param.seq_ = 3;
  139      finger3_param.angle_ = 1000;
  140      finger3_param.force_ = 200;
  141      finger3_param.speed_ = 800;
  142      finger_params.push_back(finger3_param);
  143  
  144      booster::robot::b1::DexterousFingerParameter finger4_param;
  145      finger4_param.seq_ = 4;
  146      finger4_param.angle_ = 1000;
  147      finger4_param.force_ = 200;
  148      finger4_param.speed_ = 800;
  149      finger_params.push_back(finger4_param);
  150  
  151      booster::robot::b1::DexterousFingerParameter finger5_param;
  152      finger5_param.seq_ = 5;
  153      finger5_param.angle_ = 1000;
  154      finger5_param.force_ = 200;
  155      finger5_param.speed_ = 800;
  156      finger_params.push_back(finger5_param);
  157  
  158      int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
  159      if (res != 0) {
  160          std::cout << "Paper hand failed: error = " << res << std::endl;
  161      }
  162  }
  163  
  164  void HandGrasp(booster::robot::b1::B1LocoClient &client) {
  165      std::vector<booster::robot::b1::DexterousFingerParameter> finger_params;
  166      booster::robot::b1::DexterousFingerParameter finger0_param;
  167      finger0_param.seq_ = 0;
  168      finger0_param.angle_ = 350;
  169      finger0_param.force_ = 400;
  170      finger0_param.speed_ = 800;
  171      finger_params.push_back(finger0_param);
  172  
  173      booster::robot::b1::DexterousFingerParameter finger1_param;
  174      finger1_param.seq_ = 1;
  175      finger1_param.angle_ = 350;
  176      finger1_param.force_ = 400;
  177      finger1_param.speed_ = 800;
  178      finger_params.push_back(finger1_param);
  179  
  180      booster::robot::b1::DexterousFingerParameter finger2_param;
  181      finger2_param.seq_ = 2;
  182      finger2_param.angle_ = 350;
  183      finger2_param.force_ = 400;
  184      finger2_param.speed_ = 800;
  185      finger_params.push_back(finger2_param);
  186  
  187      booster::robot::b1::DexterousFingerParameter finger3_param;
  188      finger3_param.seq_ = 3;
  189      finger3_param.angle_ = 350;
  190      finger3_param.force_ = 400;
  191      finger3_param.speed_ = 800;
  192      finger_params.push_back(finger3_param);
  193  
  194      booster::robot::b1::DexterousFingerParameter finger4_param;
  195      finger4_param.seq_ = 4;
  196      finger4_param.angle_ = 350;
  197      finger4_param.force_ = 400;
  198      finger4_param.speed_ = 800;
  199      finger_params.push_back(finger4_param);
  200  
  201      booster::robot::b1::DexterousFingerParameter finger5_param;
  202      finger5_param.seq_ = 5;
  203      finger5_param.angle_ = 350;
  204      finger5_param.force_ = 400;
  205      finger5_param.speed_ = 800;
  206      finger_params.push_back(finger5_param);
  207  
  208      int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
  209      if (res != 0) {
  210          std::cout << "Grasp hand failed: error = " << res << std::endl;
  211      }
  212  }
  213  
  214  void HandOk(booster::robot::b1::B1LocoClient &client) {
  215      std::vector<booster::robot::b1::DexterousFingerParameter> finger_params;
  216      booster::robot::b1::DexterousFingerParameter finger0_param;
  217      finger0_param.seq_ = 0;
  218      finger0_param.angle_ = 1000;
  219      finger0_param.force_ = 200;
  220      finger0_param.speed_ = 800;
  221      finger_params.push_back(finger0_param);
  222  
  223      booster::robot::b1::DexterousFingerParameter finger1_param;
  224      finger1_param.seq_ = 1;
  225      finger1_param.angle_ = 1000;
  226      finger1_param.force_ = 200;
  227      finger1_param.speed_ = 800;
  228      finger_params.push_back(finger1_param);
  229  
  230      booster::robot::b1::DexterousFingerParameter finger2_param;
  231      finger2_param.seq_ = 2;
  232      finger2_param.angle_ = 1000;
  233      finger2_param.force_ = 200;
  234      finger2_param.speed_ = 800;
  235      finger_params.push_back(finger2_param);
  236  
  237      booster::robot::b1::DexterousFingerParameter finger3_param;
  238      finger3_param.seq_ = 3;
  239      finger3_param.angle_ = 500;
  240      finger3_param.force_ = 200;
  241      finger3_param.speed_ = 800;
  242      finger_params.push_back(finger3_param);
  243  
  244      booster::robot::b1::DexterousFingerParameter finger4_param;
  245      finger4_param.seq_ = 4;
  246      finger4_param.angle_ = 400;
  247      finger4_param.force_ = 200;
  248      finger4_param.speed_ = 800;
  249      finger_params.push_back(finger4_param);
  250  
  251      booster::robot::b1::DexterousFingerParameter finger5_param;
  252      finger5_param.seq_ = 5;
  253      finger5_param.angle_ = 80;
  254      finger5_param.force_ = 200;
  255      finger5_param.speed_ = 1000;
  256      finger_params.push_back(finger5_param);
  257  
  258      int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);
  259      if (res != 0) {
  260          std::cout << "Ok hand failed: error = " << res << std::endl;
  261      }
  262  }
  263  
  264  int main(int argc, char const *argv[]) {
  265      if (argc < 2) {
  266          std::cout << "Usage: " << argv[0] << " networkInterface" << std::endl;
  267          exit(-1);
  268      }
  269      booster::robot::ChannelFactory::Instance()->Init(0, argv[1]);
  270  
  271      booster::robot::b1::B1LocoClient client;
  272      client.Init();
  273      float x, y, z, yaw, pitch;
  274      int32_t res = 0;
  275      std::string input;
  276      int32_t hand_action_count = 0;
  277      while (true) {
  278          bool need_print = false;
  279          std::getline(std::cin, input);
  280          if (!input.empty()) {
  281              if (input == "mp") {
  282                  res = client.ChangeMode(booster::robot::RobotMode::kPrepare);
  283              } else if (input == "md") {
  284                  res = client.ChangeMode(booster::robot::RobotMode::kDamping);
  285              } else if (input == "mw") {
  286                  res = client.ChangeMode(booster::robot::RobotMode::kWalking);
  287              } else if (input == "mc") {
  288                  res = client.ChangeMode(booster::robot::RobotMode::kCustom);
  289              } else if (input == "w") {
  290                  x = 0.2;
  291                  y = 0.0;
  292                  z = 0.0;
  293                  need_print = true;
  294                  res = client.Move(x, y, z);
  295              } else if (input == "l") {
  296                  x = 0.0;
  297                  y = 0.0;
  298                  z = 0.0;
  299                  need_print = true;
  300                  res = client.Move(x, y, z);
  301              } else if (input == "a") {
  302                  x = 0.0;
  303                  y = 0.2;
  304                  z = 0.0;
  305                  need_print = true;
  306                  res = client.Move(x, y, z);
  307              } else if (input == "s") {
  308                  x = -0.2;
  309                  y = 0.0;
  310                  z = 0.0;
  311                  need_print = true;
  312                  res = client.Move(x, y, z);
  313              }
  314              if (input == "d") {
  315                  x = 0.0;
  316                  y = -0.2;
  317                  z = 0.0;
  318                  need_print = true;
  319                  res = client.Move(x, y, z);
  320              } else if (input == "q") {
  321                  x = 0.0;
  322                  y = 0.0;
  323                  z = 1.0;
  324                  need_print = true;
  325                  res = client.Move(x, y, z);
  326              } else if (input == "e") {
  327                  x = 0.0;
  328                  y = 0.0;
  329                  z = -1.0;
  330                  need_print = true;
  331                  res = client.Move(x, y, z);
  332              } else if (input == "hd") {
  333                  yaw = 0.0;
  334                  pitch = 1.0;
  335  
  336                  need_print = true;
  337                  res = client.RotateHead(pitch, yaw);
  338              } else if (input == "hu") {
  339                  yaw = 0.0;
  340                  pitch = -0.3;
  341  
  342                  need_print = true;
  343                  res = client.RotateHead(pitch, yaw);
  344              } else if (input == "hr") {
  345                  yaw = -0.785;
  346                  pitch = 0.0;
  347  
  348                  need_print = true;
  349                  res = client.RotateHead(pitch, yaw);
  350              } else if (input == "hl") {
  351                  yaw = 0.785;
  352                  pitch = 0.0;
  353  
  354                  need_print = true;
  355                  res = client.RotateHead(pitch, yaw);
  356              } else if (input == "ho") {
  357                  yaw = 0.0;
  358                  pitch = 0.0;
  359  
  360                  need_print = true;
  361                  res = client.RotateHead(pitch, yaw);
  362              } else if (input == "wh") {
  363                  res = client.WaveHand(booster::robot::b1::HandAction::kHandOpen);
  364              } else if (input == "ch") {
  365                  res = client.WaveHand(booster::robot::b1::HandAction::kHandClose);
  366              } else if (input == "ld") {
  367                  res = client.LieDown();
  368              } else if (input == "gu") {
  369                  res = client.GetUp();
  370              } else if (input == "mhel") {
  371                  booster::robot::Posture tar_posture;
  372                  tar_posture.position_ = booster::robot::Position(0.35, 0.25, 0.1);
  373                  tar_posture.orientation_ = booster::robot::Orientation(-1.57, -1.57, 0.);
  374  
  375                  res = client.MoveHandEndEffectorV2(
  376                      tar_posture, 2000, booster::robot::b1::HandIndex::kLeftHand);
  377  
  378                  tar_posture.position_ = booster::robot::Position(0.35, -0.2, 0.1);
  379                  tar_posture.orientation_ = booster::robot::Orientation(1.57, -1.57, 0.);
  380                  res = client.MoveHandEndEffectorV2(
  381                      tar_posture, 2000, booster::robot::b1::HandIndex::kRightHand);
  382              } else if (input == "gopenl") {
  383                  booster::robot::b1::GripperMotionParameter motion_param;
  384                  motion_param.position_ = 500;
  385                  motion_param.force_ = 100;
  386                  motion_param.speed_ = 100;
  387  
  388                  res = client.ControlGripper(
  389                      motion_param, booster::robot::b1::GripperControlMode::kPosition,
  390                      booster::robot::b1::HandIndex::kLeftHand);
  391              } else if (input == "gft") {
  392                  booster::robot::Frame src = booster::robot::Frame::kBody;
  393                  booster::robot::Frame dst = booster::robot::Frame::kRightHand;
  394                  booster::robot::Transform transform;
  395  
  396                  res = client.GetFrameTransform(src, dst, transform);
  397                  if (res == 0) {
  398                      std::cout << "pos:" << transform.position_.x_ << " " << transform.position_.y_
  399                                << " " << transform.position_.z_ << std::endl;
  400                      std::cout << "ori:" << transform.orientation_.x_ << " " << transform.orientation_.y_
  401                                << " " << transform.orientation_.z_ << " "
  402                                << transform.orientation_.w_ << std::endl;
  403                  }
  404              } else if (input == "hcm-start") {
  405                  res = client.SwitchHandEndEffectorControlMode(true);
  406              } else if (input == "hcm-stop") {
  407                  res = client.SwitchHandEndEffectorControlMode(false);
  408              } else if (input == "hand-down") {
  409                  booster::robot::Posture tar_posture;
  410                  tar_posture.position_ = booster::robot::Position(0.28, -0.25, 0.05);
  411                  tar_posture.orientation_ = booster::robot::Orientation(0., 0., 0.);
  412  
  413                  res = client.MoveHandEndEffector(
  414                      tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand);
  415                  std::this_thread::sleep_for(std::chrono::milliseconds(300));
  416  
  417                  hand_action_count++;
  418                  int random = rand() % 3;
  419                  if (random == 0) {
  420                      HandRock(client);
  421                  } else if (random == 1) {
  422                      HandScissor(client);
  423                  } else {
  424                      HandPaper(client);
  425                  }
  426              } else if (input == "hand-up") {
  427                  booster::robot::Posture tar_posture;
  428                  tar_posture.position_ = booster::robot::Position(0.25, -0.3, 0.25);
  429                  tar_posture.orientation_ = booster::robot::Orientation(0., -1.0, 0.);
  430  
  431                  res = client.MoveHandEndEffector(
  432                      tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand);
  433  
  434                  std::this_thread::sleep_for(std::chrono::milliseconds(300));
  435  
  436                  HandPaper(client);
  437              } else if (input == "grasp") {
  438                  HandGrasp(client);
  439              } else if (input == "ok") {
  440                  HandOk(client);
  441              } else if (input == "paper") {
  442                  HandPaper(client);
  443              } else if (input == "scissor") {
  444                  HandScissor(client);
  445              } else if (input == "rock") {
  446                  HandRock(client);
  447              }
  448  
  449              if (need_print) {
  450                  std::cout << "Param: " << x << " " << y << " " << z << std::endl;
  451                  std::cout << "Head param: " << pitch << " " << yaw << std::endl;
  452              }
  453              if (res != 0) {
  454                  std::cout << "Request failed: error = " << res << std::endl;
  455              }
  456          }
  457      }
  458  
  459      return 0;
  460  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | void HandRock(booster::robot::b1::B1LocoClient &client) { | Statement / continuation | Contributes void HandRock(booster::robot::b1::B1LocoClient &client) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | std::vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params; | Configuration field | Sets std to :vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | booster::robot::b1::DexterousFingerParameter finger0_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger0_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | finger0_param.seq_ = 0; | Configuration field | Sets finger0_param.seq_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | finger0_param.angle_ = 0; | Configuration field | Sets finger0_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | finger0_param.force_ = 200; | Configuration field | Sets finger0_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | finger0_param.speed_ = 800; | Configuration field | Sets finger0_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | finger_params.push_back(finger0_param); | Statement / continuation | Contributes finger_params.push_back(finger0_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | booster::robot::b1::DexterousFingerParameter finger1_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger1_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | finger1_param.seq_ = 1; | Configuration field | Sets finger1_param.seq_ to 1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | finger1_param.angle_ = 0; | Configuration field | Sets finger1_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | finger1_param.force_ = 200; | Configuration field | Sets finger1_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | finger1_param.speed_ = 800; | Configuration field | Sets finger1_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | finger_params.push_back(finger1_param); | Statement / continuation | Contributes finger_params.push_back(finger1_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | booster::robot::b1::DexterousFingerParameter finger2_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger2_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | finger2_param.seq_ = 2; | Configuration field | Sets finger2_param.seq_ to 2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | finger2_param.angle_ = 0; | Configuration field | Sets finger2_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | finger2_param.force_ = 200; | Configuration field | Sets finger2_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | finger2_param.speed_ = 800; | Configuration field | Sets finger2_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | finger_params.push_back(finger2_param); | Statement / continuation | Contributes finger_params.push_back(finger2_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster::robot::b1::DexterousFingerParameter finger3_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger3_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | finger3_param.seq_ = 3; | Configuration field | Sets finger3_param.seq_ to 3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | finger3_param.angle_ = 0; | Configuration field | Sets finger3_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | finger3_param.force_ = 200; | Configuration field | Sets finger3_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | finger3_param.speed_ = 800; | Configuration field | Sets finger3_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | finger_params.push_back(finger3_param); | Statement / continuation | Contributes finger_params.push_back(finger3_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | booster::robot::b1::DexterousFingerParameter finger4_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger4_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | finger4_param.seq_ = 4; | Configuration field | Sets finger4_param.seq_ to 4;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | finger4_param.angle_ = 0; | Configuration field | Sets finger4_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | finger4_param.force_ = 200; | Configuration field | Sets finger4_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | finger4_param.speed_ = 800; | Configuration field | Sets finger4_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | finger_params.push_back(finger4_param); | Statement / continuation | Contributes finger_params.push_back(finger4_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | std::cout &lt;&lt; "Rock hand failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Rock hand failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | std::this_thread::sleep_for(std::chrono::milliseconds(200)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(200));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | booster::robot::b1::DexterousFingerParameter finger5_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger5_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | finger5_param.seq_ = 5; | Configuration field | Sets finger5_param.seq_ to 5;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | finger5_param.angle_ = 0; | Configuration field | Sets finger5_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | finger5_param.force_ = 200; | Configuration field | Sets finger5_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | finger5_param.speed_ = 800; | Configuration field | Sets finger5_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | finger_params.push_back(finger5_param); | Statement / continuation | Contributes finger_params.push_back(finger5_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Configuration field | Sets res to client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | std::cout &lt;&lt; "Rock hand thumb failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Rock hand thumb failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | void HandScissor(booster::robot::b1::B1LocoClient &client) { | Statement / continuation | Contributes void HandScissor(booster::robot::b1::B1LocoClient &client) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | std::vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params; | Configuration field | Sets std to :vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | booster::robot::b1::DexterousFingerParameter finger0_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger0_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | finger0_param.seq_ = 0; | Configuration field | Sets finger0_param.seq_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | finger0_param.angle_ = 0; | Configuration field | Sets finger0_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | finger0_param.force_ = 200; | Configuration field | Sets finger0_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | finger0_param.speed_ = 800; | Configuration field | Sets finger0_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | finger_params.push_back(finger0_param); | Statement / continuation | Contributes finger_params.push_back(finger0_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | booster::robot::b1::DexterousFingerParameter finger1_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger1_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | finger1_param.seq_ = 1; | Configuration field | Sets finger1_param.seq_ to 1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | finger1_param.angle_ = 0; | Configuration field | Sets finger1_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | finger1_param.force_ = 200; | Configuration field | Sets finger1_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | finger1_param.speed_ = 800; | Configuration field | Sets finger1_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | finger_params.push_back(finger1_param); | Statement / continuation | Contributes finger_params.push_back(finger1_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | booster::robot::b1::DexterousFingerParameter finger2_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger2_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | finger2_param.seq_ = 2; | Configuration field | Sets finger2_param.seq_ to 2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | finger2_param.angle_ = 1000; | Configuration field | Sets finger2_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | finger2_param.force_ = 200; | Configuration field | Sets finger2_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | finger2_param.speed_ = 800; | Configuration field | Sets finger2_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | finger_params.push_back(finger2_param); | Statement / continuation | Contributes finger_params.push_back(finger2_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | booster::robot::b1::DexterousFingerParameter finger3_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger3_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | finger3_param.seq_ = 3; | Configuration field | Sets finger3_param.seq_ to 3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | finger3_param.angle_ = 1000; | Configuration field | Sets finger3_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | finger3_param.force_ = 200; | Configuration field | Sets finger3_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | finger3_param.speed_ = 800; | Configuration field | Sets finger3_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | finger_params.push_back(finger3_param); | Statement / continuation | Contributes finger_params.push_back(finger3_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | booster::robot::b1::DexterousFingerParameter finger4_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger4_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | finger4_param.seq_ = 4; | Configuration field | Sets finger4_param.seq_ to 4;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | finger4_param.angle_ = 0; | Configuration field | Sets finger4_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | finger4_param.force_ = 200; | Configuration field | Sets finger4_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | finger4_param.speed_ = 800; | Configuration field | Sets finger4_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | finger_params.push_back(finger4_param); | Statement / continuation | Contributes finger_params.push_back(finger4_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | booster::robot::b1::DexterousFingerParameter finger5_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger5_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | finger5_param.seq_ = 5; | Configuration field | Sets finger5_param.seq_ to 5;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | finger5_param.angle_ = 0; | Configuration field | Sets finger5_param.angle_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | finger5_param.force_ = 200; | Configuration field | Sets finger5_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | finger5_param.speed_ = 800; | Configuration field | Sets finger5_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | finger_params.push_back(finger5_param); | Statement / continuation | Contributes finger_params.push_back(finger5_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | std::cout &lt;&lt; "Scissor hand failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Scissor hand failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | void HandPaper(booster::robot::b1::B1LocoClient &client) { | Statement / continuation | Contributes void HandPaper(booster::robot::b1::B1LocoClient &client) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | std::vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params; | Configuration field | Sets std to :vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | booster::robot::b1::DexterousFingerParameter finger0_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger0_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | finger0_param.seq_ = 0; | Configuration field | Sets finger0_param.seq_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | finger0_param.angle_ = 1000; | Configuration field | Sets finger0_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | finger0_param.force_ = 200; | Configuration field | Sets finger0_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | finger0_param.speed_ = 800; | Configuration field | Sets finger0_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | finger_params.push_back(finger0_param); | Statement / continuation | Contributes finger_params.push_back(finger0_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | booster::robot::b1::DexterousFingerParameter finger1_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger1_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | finger1_param.seq_ = 1; | Configuration field | Sets finger1_param.seq_ to 1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | finger1_param.angle_ = 1000; | Configuration field | Sets finger1_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | finger1_param.force_ = 200; | Configuration field | Sets finger1_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | finger1_param.speed_ = 800; | Configuration field | Sets finger1_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | finger_params.push_back(finger1_param); | Statement / continuation | Contributes finger_params.push_back(finger1_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | booster::robot::b1::DexterousFingerParameter finger2_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger2_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | finger2_param.seq_ = 2; | Configuration field | Sets finger2_param.seq_ to 2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | finger2_param.angle_ = 1000; | Configuration field | Sets finger2_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | finger2_param.force_ = 200; | Configuration field | Sets finger2_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | finger2_param.speed_ = 800; | Configuration field | Sets finger2_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | finger_params.push_back(finger2_param); | Statement / continuation | Contributes finger_params.push_back(finger2_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | booster::robot::b1::DexterousFingerParameter finger3_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger3_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | finger3_param.seq_ = 3; | Configuration field | Sets finger3_param.seq_ to 3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | finger3_param.angle_ = 1000; | Configuration field | Sets finger3_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | finger3_param.force_ = 200; | Configuration field | Sets finger3_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | finger3_param.speed_ = 800; | Configuration field | Sets finger3_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | finger_params.push_back(finger3_param); | Statement / continuation | Contributes finger_params.push_back(finger3_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | booster::robot::b1::DexterousFingerParameter finger4_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger4_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | finger4_param.seq_ = 4; | Configuration field | Sets finger4_param.seq_ to 4;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | finger4_param.angle_ = 1000; | Configuration field | Sets finger4_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | finger4_param.force_ = 200; | Configuration field | Sets finger4_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | finger4_param.speed_ = 800; | Configuration field | Sets finger4_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | finger_params.push_back(finger4_param); | Statement / continuation | Contributes finger_params.push_back(finger4_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | booster::robot::b1::DexterousFingerParameter finger5_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger5_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | finger5_param.seq_ = 5; | Configuration field | Sets finger5_param.seq_ to 5;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | finger5_param.angle_ = 1000; | Configuration field | Sets finger5_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | finger5_param.force_ = 200; | Configuration field | Sets finger5_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | finger5_param.speed_ = 800; | Configuration field | Sets finger5_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | finger_params.push_back(finger5_param); | Statement / continuation | Contributes finger_params.push_back(finger5_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | std::cout &lt;&lt; "Paper hand failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Paper hand failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | void HandGrasp(booster::robot::b1::B1LocoClient &client) { | Statement / continuation | Contributes void HandGrasp(booster::robot::b1::B1LocoClient &client) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | std::vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params; | Configuration field | Sets std to :vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | booster::robot::b1::DexterousFingerParameter finger0_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger0_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | finger0_param.seq_ = 0; | Configuration field | Sets finger0_param.seq_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | finger0_param.angle_ = 350; | Configuration field | Sets finger0_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | finger0_param.force_ = 400; | Configuration field | Sets finger0_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | finger0_param.speed_ = 800; | Configuration field | Sets finger0_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | finger_params.push_back(finger0_param); | Statement / continuation | Contributes finger_params.push_back(finger0_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | booster::robot::b1::DexterousFingerParameter finger1_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger1_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | finger1_param.seq_ = 1; | Configuration field | Sets finger1_param.seq_ to 1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | finger1_param.angle_ = 350; | Configuration field | Sets finger1_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | finger1_param.force_ = 400; | Configuration field | Sets finger1_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | finger1_param.speed_ = 800; | Configuration field | Sets finger1_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | finger_params.push_back(finger1_param); | Statement / continuation | Contributes finger_params.push_back(finger1_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | booster::robot::b1::DexterousFingerParameter finger2_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger2_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | finger2_param.seq_ = 2; | Configuration field | Sets finger2_param.seq_ to 2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | finger2_param.angle_ = 350; | Configuration field | Sets finger2_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | finger2_param.force_ = 400; | Configuration field | Sets finger2_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | finger2_param.speed_ = 800; | Configuration field | Sets finger2_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | finger_params.push_back(finger2_param); | Statement / continuation | Contributes finger_params.push_back(finger2_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | booster::robot::b1::DexterousFingerParameter finger3_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger3_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | finger3_param.seq_ = 3; | Configuration field | Sets finger3_param.seq_ to 3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | finger3_param.angle_ = 350; | Configuration field | Sets finger3_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | finger3_param.force_ = 400; | Configuration field | Sets finger3_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | finger3_param.speed_ = 800; | Configuration field | Sets finger3_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | finger_params.push_back(finger3_param); | Statement / continuation | Contributes finger_params.push_back(finger3_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | booster::robot::b1::DexterousFingerParameter finger4_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger4_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | finger4_param.seq_ = 4; | Configuration field | Sets finger4_param.seq_ to 4;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | finger4_param.angle_ = 350; | Configuration field | Sets finger4_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | finger4_param.force_ = 400; | Configuration field | Sets finger4_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | finger4_param.speed_ = 800; | Configuration field | Sets finger4_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | finger_params.push_back(finger4_param); | Statement / continuation | Contributes finger_params.push_back(finger4_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | booster::robot::b1::DexterousFingerParameter finger5_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger5_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | finger5_param.seq_ = 5; | Configuration field | Sets finger5_param.seq_ to 5;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | finger5_param.angle_ = 350; | Configuration field | Sets finger5_param.angle_ to 350;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | finger5_param.force_ = 400; | Configuration field | Sets finger5_param.force_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | finger5_param.speed_ = 800; | Configuration field | Sets finger5_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | finger_params.push_back(finger5_param); | Statement / continuation | Contributes finger_params.push_back(finger5_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | std::cout &lt;&lt; "Grasp hand failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Grasp hand failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | void HandOk(booster::robot::b1::B1LocoClient &client) { | Statement / continuation | Contributes void HandOk(booster::robot::b1::B1LocoClient &client) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | std::vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params; | Configuration field | Sets std to :vector&lt;booster::robot::b1::DexterousFingerParameter&gt; finger_params;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | booster::robot::b1::DexterousFingerParameter finger0_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger0_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | finger0_param.seq_ = 0; | Configuration field | Sets finger0_param.seq_ to 0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | finger0_param.angle_ = 1000; | Configuration field | Sets finger0_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | finger0_param.force_ = 200; | Configuration field | Sets finger0_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | finger0_param.speed_ = 800; | Configuration field | Sets finger0_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | finger_params.push_back(finger0_param); | Statement / continuation | Contributes finger_params.push_back(finger0_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | booster::robot::b1::DexterousFingerParameter finger1_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger1_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | finger1_param.seq_ = 1; | Configuration field | Sets finger1_param.seq_ to 1;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | finger1_param.angle_ = 1000; | Configuration field | Sets finger1_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | finger1_param.force_ = 200; | Configuration field | Sets finger1_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | finger1_param.speed_ = 800; | Configuration field | Sets finger1_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | finger_params.push_back(finger1_param); | Statement / continuation | Contributes finger_params.push_back(finger1_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | booster::robot::b1::DexterousFingerParameter finger2_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger2_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | finger2_param.seq_ = 2; | Configuration field | Sets finger2_param.seq_ to 2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | finger2_param.angle_ = 1000; | Configuration field | Sets finger2_param.angle_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | finger2_param.force_ = 200; | Configuration field | Sets finger2_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | finger2_param.speed_ = 800; | Configuration field | Sets finger2_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | finger_params.push_back(finger2_param); | Statement / continuation | Contributes finger_params.push_back(finger2_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | booster::robot::b1::DexterousFingerParameter finger3_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger3_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | finger3_param.seq_ = 3; | Configuration field | Sets finger3_param.seq_ to 3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | finger3_param.angle_ = 500; | Configuration field | Sets finger3_param.angle_ to 500;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | finger3_param.force_ = 200; | Configuration field | Sets finger3_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | finger3_param.speed_ = 800; | Configuration field | Sets finger3_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | finger_params.push_back(finger3_param); | Statement / continuation | Contributes finger_params.push_back(finger3_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | booster::robot::b1::DexterousFingerParameter finger4_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger4_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | finger4_param.seq_ = 4; | Configuration field | Sets finger4_param.seq_ to 4;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | finger4_param.angle_ = 400; | Configuration field | Sets finger4_param.angle_ to 400;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | finger4_param.force_ = 200; | Configuration field | Sets finger4_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | finger4_param.speed_ = 800; | Configuration field | Sets finger4_param.speed_ to 800;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | finger_params.push_back(finger4_param); | Statement / continuation | Contributes finger_params.push_back(finger4_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | booster::robot::b1::DexterousFingerParameter finger5_param; | Configuration field | Sets booster to :robot::b1::DexterousFingerParameter finger5_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | finger5_param.seq_ = 5; | Configuration field | Sets finger5_param.seq_ to 5;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | finger5_param.angle_ = 80; | Configuration field | Sets finger5_param.angle_ to 80;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | finger5_param.force_ = 200; | Configuration field | Sets finger5_param.force_ to 200;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | finger5_param.speed_ = 1000; | Configuration field | Sets finger5_param.speed_ to 1000;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | finger_params.push_back(finger5_param); | Statement / continuation | Contributes finger_params.push_back(finger5_param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes int res = client.ControlDexterousHand(finger_params, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | std::cout &lt;&lt; "Ok hand failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Ok hand failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | int main(int argc, char const *argv[]) { | Statement / continuation | Contributes int main(int argc, char const *argv[]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | if (argc &lt; 2) { | Statement / continuation | Contributes if (argc &lt; 2) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | std::cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Usage: " &lt;&lt; argv[0] &lt;&lt; " networkInterface" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | exit(-1); | Statement / continuation | Contributes exit(-1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | booster::robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]); | Configuration field | Sets booster to :robot::ChannelFactory::Instance()-&gt;Init(0, argv[1]);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | booster::robot::b1::B1LocoClient client; | Configuration field | Sets booster to :robot::b1::B1LocoClient client;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | client.Init(); | Statement / continuation | Contributes client.Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | float x, y, z, yaw, pitch; | Statement / continuation | Contributes float x, y, z, yaw, pitch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | int32_t res = 0; | Statement / continuation | Contributes int32_t res = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | std::string input; | Configuration field | Sets std to :string input;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | int32_t hand_action_count = 0; | Statement / continuation | Contributes int32_t hand_action_count = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | while (true) { | Statement / continuation | Contributes while (true) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | bool need_print = false; | Statement / continuation | Contributes bool need_print = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | std::getline(std::cin, input); | Configuration field | Sets std to :getline(std::cin, input);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | if (!input.empty()) { | Statement / continuation | Contributes if (!input.empty()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | if (input == "mp") { | Statement / continuation | Contributes if (input == "mp") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | res = client.ChangeMode(booster::robot::RobotMode::kPrepare); | Configuration field | Sets res to client.ChangeMode(booster::robot::RobotMode::kPrepare);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | } else if (input == "md") { | Statement / continuation | Contributes } else if (input == "md") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | res = client.ChangeMode(booster::robot::RobotMode::kDamping); | Configuration field | Sets res to client.ChangeMode(booster::robot::RobotMode::kDamping);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | } else if (input == "mw") { | Statement / continuation | Contributes } else if (input == "mw") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | res = client.ChangeMode(booster::robot::RobotMode::kWalking); | Configuration field | Sets res to client.ChangeMode(booster::robot::RobotMode::kWalking);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | } else if (input == "mc") { | Statement / continuation | Contributes } else if (input == "mc") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | res = client.ChangeMode(booster::robot::RobotMode::kCustom); | Configuration field | Sets res to client.ChangeMode(booster::robot::RobotMode::kCustom);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | } else if (input == "w") { | Statement / continuation | Contributes } else if (input == "w") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | x = 0.2; | Configuration field | Sets x to 0.2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | y = 0.0; | Configuration field | Sets y to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | z = 0.0; | Configuration field | Sets z to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | } else if (input == "l") { | Statement / continuation | Contributes } else if (input == "l") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | x = 0.0; | Configuration field | Sets x to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | y = 0.0; | Configuration field | Sets y to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | z = 0.0; | Configuration field | Sets z to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | } else if (input == "a") { | Statement / continuation | Contributes } else if (input == "a") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | x = 0.0; | Configuration field | Sets x to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | y = 0.2; | Configuration field | Sets y to 0.2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | z = 0.0; | Configuration field | Sets z to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | } else if (input == "s") { | Statement / continuation | Contributes } else if (input == "s") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | x = -0.2; | Configuration field | Sets x to -0.2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | y = 0.0; | Configuration field | Sets y to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | z = 0.0; | Configuration field | Sets z to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | if (input == "d") { | Statement / continuation | Contributes if (input == "d") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | x = 0.0; | Configuration field | Sets x to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | y = -0.2; | Configuration field | Sets y to -0.2;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | z = 0.0; | Configuration field | Sets z to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | } else if (input == "q") { | Statement / continuation | Contributes } else if (input == "q") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | x = 0.0; | Configuration field | Sets x to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | y = 0.0; | Configuration field | Sets y to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | z = 1.0; | Configuration field | Sets z to 1.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | } else if (input == "e") { | Statement / continuation | Contributes } else if (input == "e") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | x = 0.0; | Configuration field | Sets x to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | y = 0.0; | Configuration field | Sets y to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | z = -1.0; | Configuration field | Sets z to -1.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | res = client.Move(x, y, z); | Configuration field | Sets res to client.Move(x, y, z);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | } else if (input == "hd") { | Statement / continuation | Contributes } else if (input == "hd") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | yaw = 0.0; | Configuration field | Sets yaw to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | pitch = 1.0; | Configuration field | Sets pitch to 1.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | res = client.RotateHead(pitch, yaw); | Configuration field | Sets res to client.RotateHead(pitch, yaw);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | } else if (input == "hu") { | Statement / continuation | Contributes } else if (input == "hu") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | yaw = 0.0; | Configuration field | Sets yaw to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | pitch = -0.3; | Configuration field | Sets pitch to -0.3;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | res = client.RotateHead(pitch, yaw); | Configuration field | Sets res to client.RotateHead(pitch, yaw);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | } else if (input == "hr") { | Statement / continuation | Contributes } else if (input == "hr") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | yaw = -0.785; | Configuration field | Sets yaw to -0.785;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | pitch = 0.0; | Configuration field | Sets pitch to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | res = client.RotateHead(pitch, yaw); | Configuration field | Sets res to client.RotateHead(pitch, yaw);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | } else if (input == "hl") { | Statement / continuation | Contributes } else if (input == "hl") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | yaw = 0.785; | Configuration field | Sets yaw to 0.785;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | pitch = 0.0; | Configuration field | Sets pitch to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | res = client.RotateHead(pitch, yaw); | Configuration field | Sets res to client.RotateHead(pitch, yaw);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | } else if (input == "ho") { | Statement / continuation | Contributes } else if (input == "ho") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | yaw = 0.0; | Configuration field | Sets yaw to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | pitch = 0.0; | Configuration field | Sets pitch to 0.0;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | need_print = true; | Configuration field | Sets need_print to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | res = client.RotateHead(pitch, yaw); | Configuration field | Sets res to client.RotateHead(pitch, yaw);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | } else if (input == "wh") { | Statement / continuation | Contributes } else if (input == "wh") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | res = client.WaveHand(booster::robot::b1::HandAction::kHandOpen); | Configuration field | Sets res to client.WaveHand(booster::robot::b1::HandAction::kHandOpen);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | } else if (input == "ch") { | Statement / continuation | Contributes } else if (input == "ch") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | res = client.WaveHand(booster::robot::b1::HandAction::kHandClose); | Configuration field | Sets res to client.WaveHand(booster::robot::b1::HandAction::kHandClose);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | } else if (input == "ld") { | Statement / continuation | Contributes } else if (input == "ld") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | res = client.LieDown(); | Configuration field | Sets res to client.LieDown();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | } else if (input == "gu") { | Statement / continuation | Contributes } else if (input == "gu") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | res = client.GetUp(); | Configuration field | Sets res to client.GetUp();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | } else if (input == "mhel") { | Statement / continuation | Contributes } else if (input == "mhel") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | booster::robot::Posture tar_posture; | Configuration field | Sets booster to :robot::Posture tar_posture;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | tar_posture.position_ = booster::robot::Position(0.35, 0.25, 0.1); | Configuration field | Sets tar_posture.position_ to booster::robot::Position(0.35, 0.25, 0.1);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | tar_posture.orientation_ = booster::robot::Orientation(-1.57, -1.57, 0.); | Configuration field | Sets tar_posture.orientation_ to booster::robot::Orientation(-1.57, -1.57, 0.);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | res = client.MoveHandEndEffectorV2( | Configuration field | Sets res to client.MoveHandEndEffectorV2(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | tar_posture, 2000, booster::robot::b1::HandIndex::kLeftHand); | Statement / continuation | Contributes tar_posture, 2000, booster::robot::b1::HandIndex::kLeftHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | tar_posture.position_ = booster::robot::Position(0.35, -0.2, 0.1); | Configuration field | Sets tar_posture.position_ to booster::robot::Position(0.35, -0.2, 0.1);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | tar_posture.orientation_ = booster::robot::Orientation(1.57, -1.57, 0.); | Configuration field | Sets tar_posture.orientation_ to booster::robot::Orientation(1.57, -1.57, 0.);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | res = client.MoveHandEndEffectorV2( | Configuration field | Sets res to client.MoveHandEndEffectorV2(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | tar_posture, 2000, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes tar_posture, 2000, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | } else if (input == "gopenl") { | Statement / continuation | Contributes } else if (input == "gopenl") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | booster::robot::b1::GripperMotionParameter motion_param; | Configuration field | Sets booster to :robot::b1::GripperMotionParameter motion_param;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | motion_param.position_ = 500; | Configuration field | Sets motion_param.position_ to 500;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | motion_param.force_ = 100; | Configuration field | Sets motion_param.force_ to 100;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | motion_param.speed_ = 100; | Configuration field | Sets motion_param.speed_ to 100;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 | res = client.ControlGripper( | Configuration field | Sets res to client.ControlGripper(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | motion_param, booster::robot::b1::GripperControlMode::kPosition, | Statement / continuation | Contributes motion_param, booster::robot::b1::GripperControlMode::kPosition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | booster::robot::b1::HandIndex::kLeftHand); | Configuration field | Sets booster to :robot::b1::HandIndex::kLeftHand);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | } else if (input == "gft") { | Statement / continuation | Contributes } else if (input == "gft") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | booster::robot::Frame src = booster::robot::Frame::kBody; | Configuration field | Sets booster to :robot::Frame src = booster::robot::Frame::kBody;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | booster::robot::Frame dst = booster::robot::Frame::kRightHand; | Configuration field | Sets booster to :robot::Frame dst = booster::robot::Frame::kRightHand;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | booster::robot::Transform transform; | Configuration field | Sets booster to :robot::Transform transform;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | res = client.GetFrameTransform(src, dst, transform); | Configuration field | Sets res to client.GetFrameTransform(src, dst, transform);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | if (res == 0) { | Statement / continuation | Contributes if (res == 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | std::cout &lt;&lt; "pos:" &lt;&lt; transform.position_.x_ &lt;&lt; " " &lt;&lt; transform.position_.y_ | Configuration field | Sets std to :cout &lt;&lt; "pos:" &lt;&lt; transform.position_.x_ &lt;&lt; " " &lt;&lt; transform.position_.y_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | &lt;&lt; " " &lt;&lt; transform.position_.z_ &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; " " &lt;&lt; transform.position_.z_ &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | std::cout &lt;&lt; "ori:" &lt;&lt; transform.orientation_.x_ &lt;&lt; " " &lt;&lt; transform.orientation_.y_ | Configuration field | Sets std to :cout &lt;&lt; "ori:" &lt;&lt; transform.orientation_.x_ &lt;&lt; " " &lt;&lt; transform.orientation_.y_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | &lt;&lt; " " &lt;&lt; transform.orientation_.z_ &lt;&lt; " " | Statement / continuation | Contributes &lt;&lt; " " &lt;&lt; transform.orientation_.z_ &lt;&lt; " " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | &lt;&lt; transform.orientation_.w_ &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; transform.orientation_.w_ &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 | } else if (input == "hcm-start") { | Statement / continuation | Contributes } else if (input == "hcm-start") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | res = client.SwitchHandEndEffectorControlMode(true); | Configuration field | Sets res to client.SwitchHandEndEffectorControlMode(true);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | } else if (input == "hcm-stop") { | Statement / continuation | Contributes } else if (input == "hcm-stop") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | res = client.SwitchHandEndEffectorControlMode(false); | Configuration field | Sets res to client.SwitchHandEndEffectorControlMode(false);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | } else if (input == "hand-down") { | Statement / continuation | Contributes } else if (input == "hand-down") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | booster::robot::Posture tar_posture; | Configuration field | Sets booster to :robot::Posture tar_posture;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | tar_posture.position_ = booster::robot::Position(0.28, -0.25, 0.05); | Configuration field | Sets tar_posture.position_ to booster::robot::Position(0.28, -0.25, 0.05);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | tar_posture.orientation_ = booster::robot::Orientation(0., 0., 0.); | Configuration field | Sets tar_posture.orientation_ to booster::robot::Orientation(0., 0., 0.);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | res = client.MoveHandEndEffector( | Configuration field | Sets res to client.MoveHandEndEffector(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 415 | std::this_thread::sleep_for(std::chrono::milliseconds(300)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(300));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | hand_action_count++; | Statement / continuation | Contributes hand_action_count++; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | int random = rand() % 3; | Statement / continuation | Contributes int random = rand() % 3; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | if (random == 0) { | Statement / continuation | Contributes if (random == 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | HandRock(client); | Statement / continuation | Contributes HandRock(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | } else if (random == 1) { | Statement / continuation | Contributes } else if (random == 1) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | HandScissor(client); | Statement / continuation | Contributes HandScissor(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | HandPaper(client); | Statement / continuation | Contributes HandPaper(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 426 | } else if (input == "hand-up") { | Statement / continuation | Contributes } else if (input == "hand-up") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | booster::robot::Posture tar_posture; | Configuration field | Sets booster to :robot::Posture tar_posture;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | tar_posture.position_ = booster::robot::Position(0.25, -0.3, 0.25); | Configuration field | Sets tar_posture.position_ to booster::robot::Position(0.25, -0.3, 0.25);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | tar_posture.orientation_ = booster::robot::Orientation(0., -1.0, 0.); | Configuration field | Sets tar_posture.orientation_ to booster::robot::Orientation(0., -1.0, 0.);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 431 | res = client.MoveHandEndEffector( | Configuration field | Sets res to client.MoveHandEndEffector(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand); | Statement / continuation | Contributes tar_posture, 1000, booster::robot::b1::HandIndex::kRightHand); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | std::this_thread::sleep_for(std::chrono::milliseconds(300)); | Configuration field | Sets std to :this_thread::sleep_for(std::chrono::milliseconds(300));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 436 | HandPaper(client); | Statement / continuation | Contributes HandPaper(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | } else if (input == "grasp") { | Statement / continuation | Contributes } else if (input == "grasp") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | HandGrasp(client); | Statement / continuation | Contributes HandGrasp(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | } else if (input == "ok") { | Statement / continuation | Contributes } else if (input == "ok") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | HandOk(client); | Statement / continuation | Contributes HandOk(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | } else if (input == "paper") { | Statement / continuation | Contributes } else if (input == "paper") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | HandPaper(client); | Statement / continuation | Contributes HandPaper(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | } else if (input == "scissor") { | Statement / continuation | Contributes } else if (input == "scissor") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | HandScissor(client); | Statement / continuation | Contributes HandScissor(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 445 | } else if (input == "rock") { | Statement / continuation | Contributes } else if (input == "rock") { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | HandRock(client); | Statement / continuation | Contributes HandRock(client); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | if (need_print) { | Statement / continuation | Contributes if (need_print) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | std::cout &lt;&lt; "Param: " &lt;&lt; x &lt;&lt; " " &lt;&lt; y &lt;&lt; " " &lt;&lt; z &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Param: " &lt;&lt; x &lt;&lt; " " &lt;&lt; y &lt;&lt; " " &lt;&lt; z &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | std::cout &lt;&lt; "Head param: " &lt;&lt; pitch &lt;&lt; " " &lt;&lt; yaw &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Head param: " &lt;&lt; pitch &lt;&lt; " " &lt;&lt; yaw &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 453 | if (res != 0) { | Statement / continuation | Contributes if (res != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | std::cout &lt;&lt; "Request failed: error = " &lt;&lt; res &lt;&lt; std::endl; | Configuration field | Sets std to :cout &lt;&lt; "Request failed: error = " &lt;&lt; res &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-193f052d6a7ee7"></a>

#### 10.753 Booster_T2/docs/section05/camera_api.txt

- Package and format — · text · mode depends on caller. 46 lines.
- Role camera api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include <booster/third_party/nlohmann_json/json.hpp>
    6  
    7  namespace booster {
    8  namespace robot {
    9  namespace camera {
   10  
   11  /**
   12   * @file camera_api.hpp
   13   * @brief RPC identifiers for querying the robot camera catalog.
   14   *
   15   * This header defines the wire-level operation identifiers accepted by the
   16   * camera catalog service. Applications normally use CameraClient instead of
   17   * constructing RPC requests directly.
   18   *
   19   * @par Model support
   20   * @note Supported model: K1 | T1 | T2
   21   * @note Runtime availability requires the `booster_camera` service to be
   22   * deployed and running on the target robot. The returned catalog reflects the
   23   * camera hardware and perception configuration installed on that robot.
   24   *
   25   * @note Camera catalog identifiers occupy a separate RPC number range from
   26   * the vision service identifiers.
   27   *
   28   * @see CameraClient
   29   */
   30  
   31  /**
   32   * @brief Numeric identifiers for camera catalog RPC operations.
   33   *
   34   * These values are aligned with the camera service protocol. They are exposed
   35   * for users of CameraClient::SendApiRequest() and
   36   * CameraClient::SendApiRequestWithResponse(), and for protocol diagnostics.
   37   */
   38  enum class CameraApiId : int64_t {
   39      kGetCameras = 3100, ///< Query the configured camera catalog; supported
   40                          ///< model: K1 | T1 | T2. Requires the `booster_camera`
   41                          ///< service on the target robot.
   42  };
   43  
   44  } // namespace camera
   45  } // namespace robot
   46  } // namespace booster
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | namespace camera { | Statement / continuation | Contributes namespace camera { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | * @file camera_api.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * @brief RPC identifiers for querying the robot camera catalog. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | * This header defines the wire-level operation identifiers accepted by the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * camera catalog service. Applications normally use CameraClient instead of | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * constructing RPC requests directly. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * @par Model support | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * @note Runtime availability requires the `booster_camera` service to be | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * deployed and running on the target robot. The returned catalog reflects the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * camera hardware and perception configuration installed on that robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | * @note Camera catalog identifiers occupy a separate RPC number range from | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * the vision service identifiers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | * @see CameraClient | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * @brief Numeric identifiers for camera catalog RPC operations. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | * These values are aligned with the camera service protocol. They are exposed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * for users of CameraClient::SendApiRequest() and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * CameraClient::SendApiRequestWithResponse(), and for protocol diagnostics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | enum class CameraApiId : int64_t { | Statement / continuation | Contributes enum class CameraApiId : int64_t { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | kGetCameras = 3100, ///&lt; Query the configured camera catalog; supported | Configuration field | Sets kGetCameras to 3100, ///&lt; Query the configured camera catalog; supported. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | ///&lt; model: K1 \| T1 \| T2. Requires the `booster_camera` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | ///&lt; service on the target robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | } // namespace camera | Statement / continuation | Contributes } // namespace camera to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8fb2b8f92fd174"></a>

#### 10.754 Booster_T2/docs/section05/camera_client.txt

- Package and format — · text · mode depends on caller. 172 lines.
- Role camera client — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #pragma once
    2  
    3  #include <memory>
    4  #include <string>
    5  
    6  #include <booster/robot/camera/camera_api.hpp>
    7  #include <booster/robot/common/device_info.hpp>
    8  #include <booster/robot/rpc/rpc_client.hpp>
    9  #include <booster/robot/rpc/response.hpp>
   10  
   11  namespace booster {
   12  namespace robot {
   13  namespace camera {
   14  
   15  /**
   16   * @file camera_client.hpp
   17   * @brief Client interface for querying the robot camera catalog.
   18   *
   19   * CameraClient communicates with the camera catalog RPC service over DDS. Call
   20   * Init() before sending a request. GetCameras() returns the service JSON in a
   21   * b1::DeviceInfo object; CameraListFromDeviceInfo() can then convert it to the
   22   * strongly typed booster_interface::msg::CameraList representation.
   23   *
   24   * @par Model support
   25   * @note Supported model: K1 | T1 | T2
   26   * @note Runtime availability depends on the `booster_camera` service being
   27   * deployed and running. Catalog entries and camera capabilities vary with the
   28   * hardware and perception configuration installed on the target robot.
   29   *
   30   * @par Runtime data
   31   * The catalog combines static camera configuration with runtime camera status.
   32   * Fields such as connection state, frame ID, and stream dimensions may be
   33   * unknown or zero until the camera service receives current camera information.
   34   *
   35   * @see CameraApiId
   36   * @see booster::robot::CameraListFromDeviceInfo
   37   */
   38  
   39  /**
   40   * @brief Synchronous DDS RPC client for the robot camera catalog service.
   41   *
   42   * A client instance must be initialized for either the default robot or a
   43   * named robot before use. The convenience method GetCameras() is preferred for
   44   * normal catalog queries; the generic request methods are provided for direct
   45   * protocol access and diagnostics.
   46   *
   47   * @note Supported model: K1 | T1 | T2
   48   * @note Requires the `booster_camera` service to be deployed on the target
   49   * robot.
   50   * @note This class does not start the camera driver or the camera catalog
   51   * service. Service and camera availability must be managed separately.
   52   */
   53  class CameraClient {
   54  public:
   55      /**
   56       * @brief Constructs an uninitialized camera client.
   57       *
   58       * Call Init() or Init(const std::string &) before sending requests.
   59       */
   60      CameraClient() = default;
   61  
   62      /** @brief Destroys the camera client and releases its RPC client. */
   63      ~CameraClient() = default;
   64  
   65      /**
   66       * @brief Initializes communication with the default robot.
   67       *
   68       * Requests are sent on the default `rt/CameraApiTopic` DDS RPC channel.
   69       * Calling this function again replaces the previously initialized RPC
   70       * client.
   71       *
   72       * @note Supported model: K1 | T1 | T2
   73       */
   74      void Init();
   75  
   76      /**
   77       * @brief Initializes communication with a named robot.
   78       * @note Supported model: K1 | T1 | T2
   79       *
   80       * Requests are sent on `rt/CameraApiTopic/<robot_name>`. Use this overload
   81       * when multiple robots share the same DDS domain and the service topics are
   82       * namespaced by robot name.
   83       *
   84       * @param robot_name Robot-name suffix used by the target camera service. An
   85       * empty string selects the default `rt/CameraApiTopic` channel.
   86       *
   87       */
   88      void Init(const std::string &robot_name);
   89  
   90      /**
   91       * @brief Sends a camera RPC request and returns only its status code.
   92       * @note Supported model: K1 | T1 | T2
   93       * @note This applies to the currently defined operation.
   94       *
   95       * This method waits synchronously for a service response and discards the
   96       * response body. Use SendApiRequestWithResponse() when the response payload
   97       * is required.
   98       *
   99       * @param api_id Camera operation identifier.
  100       * @param param Serialized request body expected by the selected operation.
  101       * CameraApiId::kGetCameras currently expects an empty body.
  102       * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise
  103       * an RPC transport or service status code.
  104       *
  105       * @pre Init() or Init(const std::string &) has been called successfully.
  106       * @see booster/robot/rpc/error.hpp
  107       */
  108      int32_t SendApiRequest(CameraApiId api_id, const std::string &param);
  109  
  110      /**
  111       * @brief Sends a camera RPC request and returns the complete response.
  112       * @note Supported model: K1 | T1 | T2
  113       * @note This applies to the currently defined operation.
  114       *
  115       * The response object is populated for both successful and failed RPC
  116       * responses. Inspect Response::GetHeader() and Response::GetBody() for
  117       * protocol diagnostics or custom parsing.
  118       *
  119       * @param api_id Camera operation identifier.
  120       * @param param Serialized request body expected by the selected operation.
  121       * CameraApiId::kGetCameras currently expects an empty body.
  122       * @param[out] resp Complete RPC response, including status header and body.
  123       * @return The status code stored in `resp`. Zero indicates success;
  124       * nonzero values report a transport or service error.
  125       *
  126       * @pre Init() or Init(const std::string &) has been called successfully.
  127       * @see booster::robot::Response
  128       * @see booster/robot/rpc/error.hpp
  129       */
  130      int32_t SendApiRequestWithResponse(CameraApiId api_id, const std::string &param,
  131                                         booster::robot::Response &resp);
  132  
  133      /**
  134       * @brief Queries the cameras configured on the target robot.
  135       * @note Supported model: K1 | T1 | T2
  136       * @note The `booster_camera` service must be deployed and running. Returned
  137       * entries depend on the installed camera hardware and robot perception
  138       * configuration.
  139       * @note Runtime-derived fields such as connection state, frame ID, and
  140       * stream dimensions may be unknown or zero until camera information is
  141       * available to the service.
  142       *
  143       * On success, `info.kind_` is set to b1::DeviceInfoKind::kCamera and
  144       * `info.json_` contains the RPC response body. The body has a top-level
  145       * `cameras` array whose entries describe camera identity, mounting
  146       * position, connection state, published topics, extrinsics, and stream
  147       * encodings. Convert the result to booster_interface::msg::CameraList with
  148       * booster::robot::CameraListFromDeviceInfo().
  149       *
  150       * When the RPC status is nonzero, this method returns immediately and does
  151       * not modify `info`.
  152       *
  153       * @param[out] info Camera catalog container populated on success.
  154       * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise
  155       * an RPC transport or camera-service status code.
  156       *
  157       * @pre Init() or Init(const std::string &) has been called successfully.
  158       * @throws nlohmann::json::exception If a successful service response does
  159       * not contain valid JSON in the expected representation.
  160       * @see booster::robot::CameraListFromDeviceInfo
  161       * @see booster::robot::b1::DeviceInfo
  162       */
  163      int32_t GetCameras(b1::DeviceInfo &info);
  164  
  165  private:
  166      /** @brief Underlying synchronous DDS RPC transport, created by Init(). */
  167      std::shared_ptr<booster::robot::RpcClient> rpc_client_;
  168  };
  169  
  170  } // namespace camera
  171  } // namespace robot
  172  } // namespace booster
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/camera/camera_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/camera/camera_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/common/device_info.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/device_info.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;booster/robot/rpc/response.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/response.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | namespace camera { | Statement / continuation | Contributes namespace camera { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * @file camera_client.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * @brief Client interface for querying the robot camera catalog. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * CameraClient communicates with the camera catalog RPC service over DDS. Call | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * Init() before sending a request. GetCameras() returns the service JSON in a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * b1::DeviceInfo object; CameraListFromDeviceInfo() can then convert it to the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * strongly typed booster_interface::msg::CameraList representation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | * @par Model support | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * @note Runtime availability depends on the `booster_camera` service being | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * deployed and running. Catalog entries and camera capabilities vary with the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * hardware and perception configuration installed on the target robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | * @par Runtime data | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * The catalog combines static camera configuration with runtime camera status. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * Fields such as connection state, frame ID, and stream dimensions may be | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * unknown or zero until the camera service receives current camera information. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | * @see CameraApiId | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * @see booster::robot::CameraListFromDeviceInfo | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * @brief Synchronous DDS RPC client for the robot camera catalog service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | * A client instance must be initialized for either the default robot or a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | * named robot before use. The convenience method GetCameras() is preferred for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * normal catalog queries; the generic request methods are provided for direct | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | * protocol access and diagnostics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | * @note Requires the `booster_camera` service to be deployed on the target | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | * robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | * @note This class does not start the camera driver or the camera catalog | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | * service. Service and camera availability must be managed separately. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | class CameraClient { | Statement / continuation | Contributes class CameraClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | * @brief Constructs an uninitialized camera client. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | * Call Init() or Init(const std::string &) before sending requests. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | CameraClient() = default; | Statement / continuation | Contributes CameraClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | /** @brief Destroys the camera client and releases its RPC client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | ~CameraClient() = default; | Statement / continuation | Contributes ~CameraClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * @brief Initializes communication with the default robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | * Requests are sent on the default `rt/CameraApiTopic` DDS RPC channel. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | * Calling this function again replaces the previously initialized RPC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 | * client. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | * @brief Initializes communication with a named robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | * Requests are sent on `rt/CameraApiTopic/&lt;robot_name&gt;`. Use this overload | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | * when multiple robots share the same DDS domain and the service topics are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * namespaced by robot name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | * @param robot_name Robot-name suffix used by the target camera service. An | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * empty string selects the default `rt/CameraApiTopic` channel. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | * @brief Sends a camera RPC request and returns only its status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | * @note This applies to the currently defined operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | * This method waits synchronously for a service response and discards the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | * response body. Use SendApiRequestWithResponse() when the response payload | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | * is required. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | * @param api_id Camera operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | * @param param Serialized request body expected by the selected operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | * CameraApiId::kGetCameras currently expects an empty body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | * an RPC transport or service status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | * @pre Init() or Init(const std::string &) has been called successfully. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | * @see booster/robot/rpc/error.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | int32_t SendApiRequest(CameraApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(CameraApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | * @brief Sends a camera RPC request and returns the complete response. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | * @note This applies to the currently defined operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | * The response object is populated for both successful and failed RPC | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | * responses. Inspect Response::GetHeader() and Response::GetBody() for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | * protocol diagnostics or custom parsing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | * @param api_id Camera operation identifier. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | * @param param Serialized request body expected by the selected operation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * CameraApiId::kGetCameras currently expects an empty body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | * @param[out] resp Complete RPC response, including status header and body. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | * @return The status code stored in `resp`. Zero indicates success; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | * nonzero values report a transport or service error. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | * @pre Init() or Init(const std::string &) has been called successfully. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | * @see booster::robot::Response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | * @see booster/robot/rpc/error.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | int32_t SendApiRequestWithResponse(CameraApiId api_id, const std::string &param, | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(CameraApiId api_id, const std::string &param, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | booster::robot::Response &resp); | Configuration field | Sets booster to :robot::Response &resp);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | * @brief Queries the cameras configured on the target robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | * @note The `booster_camera` service must be deployed and running. Returned | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * entries depend on the installed camera hardware and robot perception | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | * configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * @note Runtime-derived fields such as connection state, frame ID, and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * stream dimensions may be unknown or zero until camera information is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | * available to the service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | * On success, `info.kind_` is set to b1::DeviceInfoKind::kCamera and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | * `info.json_` contains the RPC response body. The body has a top-level | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | * `cameras` array whose entries describe camera identity, mounting | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | * position, connection state, published topics, extrinsics, and stream | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | * encodings. Convert the result to booster_interface::msg::CameraList with | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | * booster::robot::CameraListFromDeviceInfo(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | * When the RPC status is nonzero, this method returns immediately and does | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | * not modify `info`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | * @param[out] info Camera catalog container populated on success. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | * @return `booster::robot::kRpcStatusCodeSuccess` (0) on success; otherwise | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | * an RPC transport or camera-service status code. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | * @pre Init() or Init(const std::string &) has been called successfully. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | * @throws nlohmann::json::exception If a successful service response does | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | * not contain valid JSON in the expected representation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | * @see booster::robot::CameraListFromDeviceInfo | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | * @see booster::robot::b1::DeviceInfo | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | int32_t GetCameras(b1::DeviceInfo &info); | Statement / continuation | Contributes int32_t GetCameras(b1::DeviceInfo &info); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | /** @brief Underlying synchronous DDS RPC transport, created by Init(). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | std::shared_ptr&lt;booster::robot::RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;booster::robot::RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | } // namespace camera | Statement / continuation | Contributes } // namespace camera to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | } // namespace robot | Statement / continuation | Contributes } // namespace robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | } // namespace booster | Statement / continuation | Contributes } // namespace booster to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e8a7cf39b87eba"></a>

#### 10.755 Booster_T2/docs/section05/channel_factory.txt

- Package and format — · text · mode depends on caller. 90 lines.
- Role channel factory — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__
    3  
    4  #include <iostream>
    5  #include <mutex>
    6  
    7  #include <booster/common/dds/dds_factory_model.hpp>
    8  #include <booster/third_party/nlohmann_json/json.hpp>
    9  
   10  namespace booster {
   11  namespace robot {
   12  
   13  /** @brief DDS topic channel type used by the SDK. */
   14  template <typename MSG>
   15  using Channel = booster::common::DdsTopicChannel<MSG>;
   16  
   17  template <typename MSG>
   18  using ChannelPtr = booster::common::DdsTopicChannelPtr<MSG>;
   19  
   20  using TopicDataTypePtr = booster::common::DdsTopicDataTypePtr;
   21  using TopicPtr = booster::common::DdsTopicPtr;
   22  
   23  /**
   24   * @brief Process-wide factory for DDS publishers and subscribers.
   25   * @note Supported model: K1 | T1 | T2
   26   * @note Endpoint availability depends on the deployed DDS services and network
   27   * configuration.
   28   */
   29  class ChannelFactory {
   30  public:
   31      /** @brief Returns the process-wide factory instance. */
   32      static ChannelFactory *Instance() {
   33          static ChannelFactory instance;
   34          return &instance;
   35      }
   36  
   37      /** @brief Initializes DDS with a domain and optional network interface. */
   38      void Init(int32_t domain_id, const std::string &network_interface = "");
   39      /** @brief Initializes DDS from a JSON configuration object. */
   40      void Init(const nlohmann::json &config);
   41      /** @brief Initializes DDS with SDK default settings. */
   42      void InitDefault(int32_t domain_id);
   43      /** @brief Loads DDS settings from a configuration file. */
   44      void InitWithConfigPath(int32_t domain_id, const std::string &config_file_path);
   45  
   46      /** @brief Closes a writer associated with a topic name. */
   47      void CloseWriter(const std::string &channel_name);
   48      /** @brief Closes a reader associated with a topic name. */
   49      void CloseReader(const std::string &channel_name);
   50      /** @brief Closes and releases a topic object. */
   51      void CloseTopic(TopicPtr topic);
   52  
   53      template <typename MSG>
   54      /** @brief Creates a DDS writer channel. Returns null if the factory is uninitialized. */
   55      ChannelPtr<MSG> CreateSendChannel(const std::string &name, bool reliable = false) {
   56          if (dds_factory_model_ == nullptr) {
   57              std::cerr << "ChannelFactory is not initialized before creating writer for " << name << std::endl;
   58              return nullptr;
   59          }
   60          ChannelPtr<MSG> channel_ptr = dds_factory_model_->CreateTopicChannel<MSG>(name);
   61          dds_factory_model_->SetWriter(channel_ptr, reliable);
   62          return channel_ptr;
   63      }
   64  
   65      template <typename MSG>
   66      /** @brief Creates a DDS reader channel and installs @p handler. */
   67      ChannelPtr<MSG> CreateRecvChannel(
   68          const std::string &name,
   69          std::function<void(const void *)> handler,
   70          bool reliable = false,
   71          const common::DdsReaderExecutorOptions &executor_options = {}) {
   72          if (dds_factory_model_ == nullptr) {
   73              std::cerr << "ChannelFactory is not initialized before creating reader for " << name << std::endl;
   74              return nullptr;
   75          }
   76          ChannelPtr<MSG> channel_ptr = dds_factory_model_->CreateTopicChannel<MSG>(name);
   77          dds_factory_model_->SetReader(channel_ptr, handler, reliable, executor_options);
   78          return channel_ptr;
   79      }
   80  
   81  private:
   82      bool initialized_ = false;
   83      std::mutex mutex_;
   84      common::DdsFactoryModelPtr dds_factory_model_;
   85  };
   86  
   87  }
   88  } // namespace booster::robot
   89  
   90  #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/common/dds/dds_factory_model.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/common/dds/dds_factory_model.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | /** @brief DDS topic channel type used by the SDK. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | using Channel = booster::common::DdsTopicChannel&lt;MSG&gt;; | Statement / continuation | Contributes using Channel = booster::common::DdsTopicChannel&lt;MSG&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | using ChannelPtr = booster::common::DdsTopicChannelPtr&lt;MSG&gt;; | Statement / continuation | Contributes using ChannelPtr = booster::common::DdsTopicChannelPtr&lt;MSG&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | using TopicDataTypePtr = booster::common::DdsTopicDataTypePtr; | Statement / continuation | Contributes using TopicDataTypePtr = booster::common::DdsTopicDataTypePtr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | using TopicPtr = booster::common::DdsTopicPtr; | Statement / continuation | Contributes using TopicPtr = booster::common::DdsTopicPtr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * @brief Process-wide factory for DDS publishers and subscribers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * @note Endpoint availability depends on the deployed DDS services and network | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | class ChannelFactory { | Statement / continuation | Contributes class ChannelFactory { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | /** @brief Returns the process-wide factory instance. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | static ChannelFactory *Instance() { | Statement / continuation | Contributes static ChannelFactory *Instance() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | static ChannelFactory instance; | Statement / continuation | Contributes static ChannelFactory instance; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | return &instance; | Statement / continuation | Contributes return &instance; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | /** @brief Initializes DDS with a domain and optional network interface. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | void Init(int32_t domain_id, const std::string &network_interface = ""); | Statement / continuation | Contributes void Init(int32_t domain_id, const std::string &network_interface = ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | /** @brief Initializes DDS from a JSON configuration object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | void Init(const nlohmann::json &config); | Statement / continuation | Contributes void Init(const nlohmann::json &config); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | /** @brief Initializes DDS with SDK default settings. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | void InitDefault(int32_t domain_id); | Statement / continuation | Contributes void InitDefault(int32_t domain_id); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | /** @brief Loads DDS settings from a configuration file. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | void InitWithConfigPath(int32_t domain_id, const std::string &config_file_path); | Statement / continuation | Contributes void InitWithConfigPath(int32_t domain_id, const std::string &config_file_path); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | /** @brief Closes a writer associated with a topic name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | void CloseWriter(const std::string &channel_name); | Statement / continuation | Contributes void CloseWriter(const std::string &channel_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | /** @brief Closes a reader associated with a topic name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | void CloseReader(const std::string &channel_name); | Statement / continuation | Contributes void CloseReader(const std::string &channel_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | /** @brief Closes and releases a topic object. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | void CloseTopic(TopicPtr topic); | Statement / continuation | Contributes void CloseTopic(TopicPtr topic); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | /** @brief Creates a DDS writer channel. Returns null if the factory is uninitialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | ChannelPtr&lt;MSG&gt; CreateSendChannel(const std::string &name, bool reliable = false) { | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; CreateSendChannel(const std::string &name, bool reliable = false) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | if (dds_factory_model_ == nullptr) { | Statement / continuation | Contributes if (dds_factory_model_ == nullptr) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | std::cerr &lt;&lt; "ChannelFactory is not initialized before creating writer for " &lt;&lt; name &lt;&lt; std::endl; | Configuration field | Sets std to :cerr &lt;&lt; "ChannelFactory is not initialized before creating writer for " &lt;&lt; name &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | return nullptr; | Statement / continuation | Contributes return nullptr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | ChannelPtr&lt;MSG&gt; channel_ptr = dds_factory_model_-&gt;CreateTopicChannel&lt;MSG&gt;(name); | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; channel_ptr = dds_factory_model_-&gt;CreateTopicChannel&lt;MSG&gt;(name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | dds_factory_model_-&gt;SetWriter(channel_ptr, reliable); | Statement / continuation | Contributes dds_factory_model_-&gt;SetWriter(channel_ptr, reliable); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | return channel_ptr; | Statement / continuation | Contributes return channel_ptr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | /** @brief Creates a DDS reader channel and installs @p handler. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | ChannelPtr&lt;MSG&gt; CreateRecvChannel( | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; CreateRecvChannel( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | const std::string &name, | Statement / continuation | Contributes const std::string &name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | std::function&lt;void(const void *)&gt; handler, | Configuration field | Sets std to :function&lt;void(const void *)&gt; handler,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | bool reliable = false, | Statement / continuation | Contributes bool reliable = false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | const common::DdsReaderExecutorOptions &executor_options = {}) { | Statement / continuation | Contributes const common::DdsReaderExecutorOptions &executor_options = {}) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | if (dds_factory_model_ == nullptr) { | Statement / continuation | Contributes if (dds_factory_model_ == nullptr) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | std::cerr &lt;&lt; "ChannelFactory is not initialized before creating reader for " &lt;&lt; name &lt;&lt; std::endl; | Configuration field | Sets std to :cerr &lt;&lt; "ChannelFactory is not initialized before creating reader for " &lt;&lt; name &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | return nullptr; | Statement / continuation | Contributes return nullptr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | ChannelPtr&lt;MSG&gt; channel_ptr = dds_factory_model_-&gt;CreateTopicChannel&lt;MSG&gt;(name); | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; channel_ptr = dds_factory_model_-&gt;CreateTopicChannel&lt;MSG&gt;(name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | dds_factory_model_-&gt;SetReader(channel_ptr, handler, reliable, executor_options); | Statement / continuation | Contributes dds_factory_model_-&gt;SetReader(channel_ptr, handler, reliable, executor_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | return channel_ptr; | Statement / continuation | Contributes return channel_ptr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | bool initialized_ = false; | Statement / continuation | Contributes bool initialized_ = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | std::mutex mutex_; | Configuration field | Sets std to :mutex mutex_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | common::DdsFactoryModelPtr dds_factory_model_; | Configuration field | Sets common to :DdsFactoryModelPtr dds_factory_model_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ | Preprocessor directive | Applies #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_FACTORY_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-9308bef502545f"></a>

#### 10.756 Booster_T2/docs/section05/channel_publisher.txt

- Package and format — · text · mode depends on caller. 69 lines.
- Role channel publisher — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__
    3  
    4  #include <memory>
    5  #include <string>
    6  
    7  #include <booster/robot/channel/channel_factory.hpp>
    8  #include <booster/robot/rpc/request.hpp>
    9  
   10  namespace booster {
   11  namespace robot {
   12  
   13  /** @brief Typed DDS publisher wrapper. */
   14  template <typename MSG>
   15  class ChannelPublisher {
   16  public:
   17      /** @brief Creates a publisher for @p channel_name. */
   18      explicit ChannelPublisher(const std::string &channel_name, bool reliable = false) :
   19          channel_name_(channel_name),
   20          reliable_(reliable) {
   21      }
   22  
   23      /** @brief Creates the underlying writer; ChannelFactory must be initialized first. */
   24      void InitChannel() {
   25          channel_ptr_ = ChannelFactory::Instance()->CreateSendChannel<MSG>(channel_name_, reliable_);
   26      }
   27  
   28      /** @brief Publishes @p msg. @return false when no writer is initialized or write fails. */
   29      bool Write(MSG *msg) {
   30          if (channel_ptr_) {
   31              return channel_ptr_->Write(msg);
   32          }
   33          return false;
   34      }
   35  
   36      /** @brief Closes the underlying writer. */
   37      void CloseChannel() {
   38          if (channel_ptr_) {
   39              ChannelFactory::Instance()->CloseWriter(channel_name_);
   40              channel_ptr_.reset();
   41          }
   42      }
   43  
   44      /** @brief Returns the DDS topic name. */
   45      const std::string &GetChannelName() const {
   46          return channel_name_;
   47      }
   48  
   49      /** @brief Returns the number of currently matched readers. */
   50      size_t GetMatchedSubscriptionsCount() const {
   51          if (channel_ptr_ == nullptr) {
   52              return 0;
   53          }
   54          return channel_ptr_->GetMatchedSubscriptionsCount();
   55      }
   56  
   57  private:
   58      std::string channel_name_;
   59      bool reliable_{false};
   60      ChannelPtr<MSG> channel_ptr_;
   61  };
   62  
   63  template <typename MSG>
   64  using ChannelPublisherPtr = std::shared_ptr<ChannelPublisher<MSG>>;
   65  
   66  }
   67  } // namespace booster::robot
   68  
   69  #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;booster/robot/rpc/request.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/request.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | /** @brief Typed DDS publisher wrapper. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | class ChannelPublisher { | Statement / continuation | Contributes class ChannelPublisher { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | /** @brief Creates a publisher for @p channel_name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | explicit ChannelPublisher(const std::string &channel_name, bool reliable = false) : | Statement / continuation | Contributes explicit ChannelPublisher(const std::string &channel_name, bool reliable = false) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | channel_name_(channel_name), | Statement / continuation | Contributes channel_name_(channel_name), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | reliable_(reliable) { | Statement / continuation | Contributes reliable_(reliable) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** @brief Creates the underlying writer; ChannelFactory must be initialized first. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | void InitChannel() { | Statement / continuation | Contributes void InitChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | channel_ptr_ = ChannelFactory::Instance()-&gt;CreateSendChannel&lt;MSG&gt;(channel_name_, reliable_); | Configuration field | Sets channel_ptr_ to ChannelFactory::Instance()-&gt;CreateSendChannel&lt;MSG&gt;(channel_name_, reliable_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | /** @brief Publishes @p msg. @return false when no writer is initialized or write fails. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | bool Write(MSG *msg) { | Statement / continuation | Contributes bool Write(MSG *msg) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | if (channel_ptr_) { | Statement / continuation | Contributes if (channel_ptr_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | return channel_ptr_-&gt;Write(msg); | Statement / continuation | Contributes return channel_ptr_-&gt;Write(msg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | return false; | Statement / continuation | Contributes return false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | /** @brief Closes the underlying writer. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | void CloseChannel() { | Statement / continuation | Contributes void CloseChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | if (channel_ptr_) { | Statement / continuation | Contributes if (channel_ptr_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ChannelFactory::Instance()-&gt;CloseWriter(channel_name_); | Configuration field | Sets ChannelFactory to :Instance()-&gt;CloseWriter(channel_name_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | channel_ptr_.reset(); | Statement / continuation | Contributes channel_ptr_.reset(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /** @brief Returns the DDS topic name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | const std::string &GetChannelName() const { | Statement / continuation | Contributes const std::string &GetChannelName() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | return channel_name_; | Statement / continuation | Contributes return channel_name_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | /** @brief Returns the number of currently matched readers. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | size_t GetMatchedSubscriptionsCount() const { | Statement / continuation | Contributes size_t GetMatchedSubscriptionsCount() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | if (channel_ptr_ == nullptr) { | Statement / continuation | Contributes if (channel_ptr_ == nullptr) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | return channel_ptr_-&gt;GetMatchedSubscriptionsCount(); | Statement / continuation | Contributes return channel_ptr_-&gt;GetMatchedSubscriptionsCount(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | std::string channel_name_; | Configuration field | Sets std to :string channel_name_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | bool reliable_{false}; | Statement / continuation | Contributes bool reliable_{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ChannelPtr&lt;MSG&gt; channel_ptr_; | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; channel_ptr_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | using ChannelPublisherPtr = std::shared_ptr&lt;ChannelPublisher&lt;MSG&gt;&gt;; | Statement / continuation | Contributes using ChannelPublisherPtr = std::shared_ptr&lt;ChannelPublisher&lt;MSG&gt;&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ | Preprocessor directive | Applies #endif // __BOOSTER_ROBOTICS_SDK_CHANNEL_PUBLISHER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-46b87ee7f60340"></a>

#### 10.757 Booster_T2/docs/section05/channel_subscriber.txt

- Package and format — · text · mode depends on caller. 132 lines.
- Role channel subscriber — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__
    2  #define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__
    3  
    4  #include <iostream>
    5  
    6  #include <booster/robot/channel/channel_factory.hpp>
    7  #include <booster/robot/rpc/response.hpp>
    8  
    9  namespace booster {
   10  namespace robot {
   11  
   12  /** @brief Queue overflow policy exposed by the DDS executor. */
   13  using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy;
   14  /** @brief Queue metrics exposed by the DDS executor. */
   15  using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics;
   16  
   17  /** @brief Reliability and callback queue options for a subscriber. */
   18  struct ChannelSubscriberOptions {
   19      bool reliable{false};
   20      common::DdsReaderExecutorOptions executor_options{};
   21  };
   22  
   23  /** @brief Typed DDS subscriber wrapper. */
   24  template <typename MSG>
   25  class ChannelSubscriber {
   26  public:
   27      /** @brief Creates a subscriber with optional reliability. */
   28      explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) :
   29          channel_name_(channel_name) {
   30          options_.reliable = reliable;
   31      }
   32  
   33      /** @brief Creates a subscriber with explicit executor options. */
   34      explicit ChannelSubscriber(
   35          const std::string &channel_name,
   36          const ChannelSubscriberOptions &options) :
   37          channel_name_(channel_name),
   38          options_(options) {
   39      }
   40  
   41      template <class F,
   42                std::enable_if_t<
   43                    std::is_invocable_r_v<void, F, const void *>, int> = 0>
   44      /** @brief Creates a subscriber and callback with optional reliability. */
   45      explicit ChannelSubscriber(const std::string &channel_name,
   46                                 F &&handler,
   47                                 bool reliable = false) :
   48          channel_name_(channel_name),
   49          handler_(std::forward<F>(handler)) {
   50          options_.reliable = reliable;
   51      }
   52  
   53      template <class F,
   54                std::enable_if_t<
   55                    std::is_invocable_r_v<void, F, const void *>, int> = 0>
   56      /** @brief Creates a subscriber, callback and executor options. */
   57      explicit ChannelSubscriber(
   58          const std::string &channel_name,
   59          F &&handler,
   60          const ChannelSubscriberOptions &options) :
   61          channel_name_(channel_name),
   62          handler_(std::forward<F>(handler)),
   63          options_(options) {
   64      }
   65  
   66      /** @brief Sets the callback and initializes the reader. */
   67      void InitChannel(const std::function<void(const void *)> &handler) {
   68          handler_ = handler;
   69          InitChannel();
   70      }
   71  
   72      /** @brief Initializes the reader using the configured callback. */
   73      void InitChannel() {
   74          if (handler_) {
   75              std::cout << "ChannelSubscriber::InitChannel: setting reliability: "
   76                        << options_.reliable << ", queue_capacity: "
   77                        << options_.executor_options.queue_capacity << std::endl;
   78              channel_ptr_ = ChannelFactory::Instance()->CreateRecvChannel<MSG>(
   79                  channel_name_,
   80                  handler_,
   81                  options_.reliable,
   82                  options_.executor_options);
   83          } else {
   84              std::cerr << "ChannelSubscriber::InitChannel: handler is not set" << std::endl;
   85          }
   86      }
   87  
   88      /** @brief Closes the underlying reader. */
   89      void CloseChannel() {
   90          if (channel_ptr_) {
   91              ChannelFactory::Instance()->CloseReader(channel_name_);
   92              channel_ptr_.reset();
   93          }
   94      }
   95  
   96      /** @brief Returns the DDS topic name. */
   97      const std::string &GetChannelName() const {
   98          return channel_name_;
   99      }
  100  
  101      /** @brief Returns callback queue metrics, or zero metrics when uninitialized. */
  102      ChannelSubscriberMetrics GetMetrics() const {
  103          if (channel_ptr_ == nullptr) {
  104              return ChannelSubscriberMetrics();
  105          }
  106          return channel_ptr_->GetReaderExecutorMetrics();
  107      }
  108  
  109      /** @brief Returns the number of currently matched writers. */
  110      size_t GetMatchedPublicationsCount() const {
  111          if (channel_ptr_ == nullptr) {
  112              return 0;
  113          }
  114          return channel_ptr_->GetMatchedPublicationsCount();
  115      }
  116  
  117      /** @brief Returns the configured subscriber options. */
  118      const ChannelSubscriberOptions &GetOptions() const {
  119          return options_;
  120      }
  121  
  122  private:
  123      std::string channel_name_;
  124      ChannelPtr<MSG> channel_ptr_;
  125      std::function<void(const void *)> handler_;
  126      ChannelSubscriberOptions options_;
  127  };
  128  
  129  }
  130  } // namespace booster::robot
  131  
  132  #endif
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ | Preprocessor directive | Applies #ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ | Preprocessor directive | Applies #define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/channel/channel_factory.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/channel/channel_factory.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/rpc/response.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/response.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** @brief Queue overflow policy exposed by the DDS executor. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy; | Statement / continuation | Contributes using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | /** @brief Queue metrics exposed by the DDS executor. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics; | Statement / continuation | Contributes using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | /** @brief Reliability and callback queue options for a subscriber. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | struct ChannelSubscriberOptions { | Statement / continuation | Contributes struct ChannelSubscriberOptions { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | bool reliable{false}; | Statement / continuation | Contributes bool reliable{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | common::DdsReaderExecutorOptions executor_options{}; | Configuration field | Sets common to :DdsReaderExecutorOptions executor_options{};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** @brief Typed DDS subscriber wrapper. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | template &lt;typename MSG&gt; | Statement / continuation | Contributes template &lt;typename MSG&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | class ChannelSubscriber { | Statement / continuation | Contributes class ChannelSubscriber { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | /** @brief Creates a subscriber with optional reliability. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) : | Statement / continuation | Contributes explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | channel_name_(channel_name) { | Statement / continuation | Contributes channel_name_(channel_name) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | options_.reliable = reliable; | Configuration field | Sets options_.reliable to reliable;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | /** @brief Creates a subscriber with explicit executor options. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | explicit ChannelSubscriber( | Statement / continuation | Contributes explicit ChannelSubscriber( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | const std::string &channel_name, | Statement / continuation | Contributes const std::string &channel_name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | const ChannelSubscriberOptions &options) : | Statement / continuation | Contributes const ChannelSubscriberOptions &options) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | channel_name_(channel_name), | Statement / continuation | Contributes channel_name_(channel_name), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | options_(options) { | Statement / continuation | Contributes options_(options) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | template &lt;class F, | Statement / continuation | Contributes template &lt;class F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | std::enable_if_t&lt; | Configuration field | Sets std to :enable_if_t&lt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | std::is_invocable_r_v&lt;void, F, const void *&gt;, int&gt; = 0&gt; | Configuration field | Sets std to :is_invocable_r_v&lt;void, F, const void *&gt;, int&gt; = 0&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | /** @brief Creates a subscriber and callback with optional reliability. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | explicit ChannelSubscriber(const std::string &channel_name, | Statement / continuation | Contributes explicit ChannelSubscriber(const std::string &channel_name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | F &&handler, | Statement / continuation | Contributes F &&handler, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | bool reliable = false) : | Statement / continuation | Contributes bool reliable = false) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | channel_name_(channel_name), | Statement / continuation | Contributes channel_name_(channel_name), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | handler_(std::forward&lt;F&gt;(handler)) { | Statement / continuation | Contributes handler_(std::forward&lt;F&gt;(handler)) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | options_.reliable = reliable; | Configuration field | Sets options_.reliable to reliable;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | template &lt;class F, | Statement / continuation | Contributes template &lt;class F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | std::enable_if_t&lt; | Configuration field | Sets std to :enable_if_t&lt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | std::is_invocable_r_v&lt;void, F, const void *&gt;, int&gt; = 0&gt; | Configuration field | Sets std to :is_invocable_r_v&lt;void, F, const void *&gt;, int&gt; = 0&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | /** @brief Creates a subscriber, callback and executor options. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | explicit ChannelSubscriber( | Statement / continuation | Contributes explicit ChannelSubscriber( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | const std::string &channel_name, | Statement / continuation | Contributes const std::string &channel_name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | F &&handler, | Statement / continuation | Contributes F &&handler, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | const ChannelSubscriberOptions &options) : | Statement / continuation | Contributes const ChannelSubscriberOptions &options) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | channel_name_(channel_name), | Statement / continuation | Contributes channel_name_(channel_name), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | handler_(std::forward&lt;F&gt;(handler)), | Statement / continuation | Contributes handler_(std::forward&lt;F&gt;(handler)), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | options_(options) { | Statement / continuation | Contributes options_(options) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | /** @brief Sets the callback and initializes the reader. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | void InitChannel(const std::function&lt;void(const void *)&gt; &handler) { | Statement / continuation | Contributes void InitChannel(const std::function&lt;void(const void *)&gt; &handler) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | handler_ = handler; | Configuration field | Sets handler_ to handler;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | InitChannel(); | Statement / continuation | Contributes InitChannel(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | /** @brief Initializes the reader using the configured callback. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | void InitChannel() { | Statement / continuation | Contributes void InitChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | if (handler_) { | Statement / continuation | Contributes if (handler_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | std::cout &lt;&lt; "ChannelSubscriber::InitChannel: setting reliability: " | Configuration field | Sets std to :cout &lt;&lt; "ChannelSubscriber::InitChannel: setting reliability: ". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | &lt;&lt; options_.reliable &lt;&lt; ", queue_capacity: " | Statement / continuation | Contributes &lt;&lt; options_.reliable &lt;&lt; ", queue_capacity: " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; options_.executor_options.queue_capacity &lt;&lt; std::endl; | Statement / continuation | Contributes &lt;&lt; options_.executor_options.queue_capacity &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | channel_ptr_ = ChannelFactory::Instance()-&gt;CreateRecvChannel&lt;MSG&gt;( | Configuration field | Sets channel_ptr_ to ChannelFactory::Instance()-&gt;CreateRecvChannel&lt;MSG&gt;(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | channel_name_, | Statement / continuation | Contributes channel_name_, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | handler_, | Statement / continuation | Contributes handler_, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | options_.reliable, | Statement / continuation | Contributes options_.reliable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | options_.executor_options); | Statement / continuation | Contributes options_.executor_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | std::cerr &lt;&lt; "ChannelSubscriber::InitChannel: handler is not set" &lt;&lt; std::endl; | Configuration field | Sets std to :cerr &lt;&lt; "ChannelSubscriber::InitChannel: handler is not set" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | /** @brief Closes the underlying reader. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | void CloseChannel() { | Statement / continuation | Contributes void CloseChannel() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | if (channel_ptr_) { | Statement / continuation | Contributes if (channel_ptr_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | ChannelFactory::Instance()-&gt;CloseReader(channel_name_); | Configuration field | Sets ChannelFactory to :Instance()-&gt;CloseReader(channel_name_);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | channel_ptr_.reset(); | Statement / continuation | Contributes channel_ptr_.reset(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | /** @brief Returns the DDS topic name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | const std::string &GetChannelName() const { | Statement / continuation | Contributes const std::string &GetChannelName() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | return channel_name_; | Statement / continuation | Contributes return channel_name_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | /** @brief Returns callback queue metrics, or zero metrics when uninitialized. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | ChannelSubscriberMetrics GetMetrics() const { | Statement / continuation | Contributes ChannelSubscriberMetrics GetMetrics() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | if (channel_ptr_ == nullptr) { | Statement / continuation | Contributes if (channel_ptr_ == nullptr) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | return ChannelSubscriberMetrics(); | Statement / continuation | Contributes return ChannelSubscriberMetrics(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | return channel_ptr_-&gt;GetReaderExecutorMetrics(); | Statement / continuation | Contributes return channel_ptr_-&gt;GetReaderExecutorMetrics(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | /** @brief Returns the number of currently matched writers. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | size_t GetMatchedPublicationsCount() const { | Statement / continuation | Contributes size_t GetMatchedPublicationsCount() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | if (channel_ptr_ == nullptr) { | Statement / continuation | Contributes if (channel_ptr_ == nullptr) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | return channel_ptr_-&gt;GetMatchedPublicationsCount(); | Statement / continuation | Contributes return channel_ptr_-&gt;GetMatchedPublicationsCount(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | /** @brief Returns the configured subscriber options. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | const ChannelSubscriberOptions &GetOptions() const { | Statement / continuation | Contributes const ChannelSubscriberOptions &GetOptions() const { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | return options_; | Statement / continuation | Contributes return options_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | std::string channel_name_; | Configuration field | Sets std to :string channel_name_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | ChannelPtr&lt;MSG&gt; channel_ptr_; | Statement / continuation | Contributes ChannelPtr&lt;MSG&gt; channel_ptr_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | std::function&lt;void(const void *)&gt; handler_; | Configuration field | Sets std to :function&lt;void(const void *)&gt; handler_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | ChannelSubscriberOptions options_; | Statement / continuation | Contributes ChannelSubscriberOptions options_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | } // namespace booster::robot | Statement / continuation | Contributes } // namespace booster::robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | #endif | Preprocessor directive | Applies #endif before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |

<a id="f-ba465bf5c20e76"></a>

#### 10.758 Booster_T2/docs/section05/high_level_headers.txt

- Package and format — · text · mode depends on caller. 40 lines.
- Role high level headers — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/api.hpp
    2  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/client.hpp
    3  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/const.hpp
    4  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_capture_stream.h
    5  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_localizer.h
    6  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h
    7  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_player.h
    8  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_recorder.h
    9  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_types.h
   10  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp
   11  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp
   12  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp
   13  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp
   14  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp
   15  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_api.hpp
   16  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_client.hpp
   17  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp
   18  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_publisher.hpp
   19  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp
   20  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/camera_info_parser.hpp
   21  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp
   22  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp
   23  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/entities.hpp
   24  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/robot_shared.hpp
   25  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_api.hpp
   26  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_client.hpp
   27  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/error.hpp
   28  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request.hpp
   29  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request_header.hpp
   30  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response.hpp
   31  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response_header.hpp
   32  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp
   33  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp
   34  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_api.hpp
   35  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_client.hpp
   36  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_api.hpp
   37  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_client.hpp
   38  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api.hpp
   39  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api_const.hpp
   40  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_client.hpp
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/const.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/ai/const.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_capture_stream.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_capture_stream.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_localizer.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_localizer.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_player.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_player.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_recorder.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_recorder.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_types.h | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_types.h to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/camera/camera_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_publisher.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_publisher.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/camera_info_parser.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/camera_info_parser.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/entities.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/entities.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/robot_shared.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/robot_shared.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/device/light/light_control_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/error.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/error.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request_header.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/request_header.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response_header.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/response_header.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/handeye_calib_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/vision/vision_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api_const.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_api_const.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_client.hpp | Statement / continuation | Contributes /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/x5_camera/x5_camera_client.hpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e020a3d0875621"></a>

#### 10.759 Booster_T2/docs/section05/light_api.txt

- Package and format — · text · mode depends on caller. 197 lines.
- Role light api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  
    2  ---------------- light_control_api.hpp ----------------
    3  #pragma once
    4  
    5  #include <string>
    6  #include <vector>
    7  
    8  #include <booster/third_party/nlohmann_json/json.hpp>
    9  
   10  namespace booster {
   11  namespace robot {
   12  namespace light {
   13  
   14  /** @brief Light-control RPC identifiers. The service is hardware-dependent. */
   15  enum class LightApiId {
   16      kSetLEDLightColor = 2000,   ///< Set all controlled LEDs to one color.
   17      kStopLEDLightControl = 2001, ///< Stop the active LED control request.
   18      kSetLEDLightColors = 2002   ///< Set an ordered color for each controlled LED.
   19  };
   20  
   21  /** @brief RGB color for one LED channel (each component is 0..255). */
   22  class SetLEDLightColorParameter {
   23  public:
   24      /** @brief Constructs black. */
   25      SetLEDLightColorParameter() = default;
   26      /** @brief Constructs a color from RGB components. */
   27      SetLEDLightColorParameter(uint8_t r, uint8_t g, uint8_t b) :
   28          r_(r), g_(g), b_(b) {
   29      }
   30      /** @brief Constructs from a hexadecimal string such as `#RRGGBB`. */
   31      SetLEDLightColorParameter(const std::string &color) {
   32          bool success = false;
   33  
   34          if (color.size() == 7 && color[0] == '#') {
   35              try {
   36                  int r_val = std::stoi(color.substr(1, 2), nullptr, 16);
   37                  int g_val = std::stoi(color.substr(3, 2), nullptr, 16);
   38                  int b_val = std::stoi(color.substr(5, 2), nullptr, 16);
   39  
   40                  r_ = static_cast<uint8_t>(r_val);
   41                  g_ = static_cast<uint8_t>(g_val);
   42                  b_ = static_cast<uint8_t>(b_val);
   43                  success = true;
   44              } catch (const std::exception &e) {
   45                  success = false;
   46              }
   47          }
   48      }
   49  
   50      /** @brief Loads `r`, `g` and `b` from JSON. */
   51      void FromJson(nlohmann::json &json) {
   52          r_ = json["r"];
   53          g_ = json["g"];
   54          b_ = json["b"];
   55      }
   56      /** @brief Serializes this color to JSON. */
   57      nlohmann::json ToJson() const {
   58          nlohmann::json json;
   59          json["r"] = r_;
   60          json["g"] = g_;
   61          json["b"] = b_;
   62          return json;
   63      }
   64  
   65  public:
   66      uint8_t r_ = 0;
   67      uint8_t g_ = 0;
   68      uint8_t b_ = 0;
   69  };
   70  
   71  /** @brief Ordered RGB colors for a multi-LED strip or array. */
   72  class SetLEDLightColorsParameter {
   73  public:
   74      SetLEDLightColorsParameter() = default;
   75      explicit SetLEDLightColorsParameter(const std::vector<SetLEDLightColorParameter> &colors) :
   76          colors_(colors) {
   77      }
   78  
   79      /** @brief Loads the `colors` array from JSON. */
   80      void FromJson(nlohmann::json &json) {
   81          colors_.clear();
   82          for (const auto &color_json : json["colors"]) {
   83              auto item_json = color_json;
   84              SetLEDLightColorParameter color;
   85              color.FromJson(item_json);
   86              colors_.push_back(color);
   87          }
   88      }
   89  
   90      /** @brief Serializes the color array to JSON. */
   91      nlohmann::json ToJson() const {
   92          nlohmann::json json;
   93          json["colors"] = nlohmann::json::array();
   94          for (const auto &color : colors_) {
   95              json["colors"].push_back(color.ToJson());
   96          }
   97          return json;
   98      }
   99  
  100  public:
  101      std::vector<SetLEDLightColorParameter> colors_;
  102  };
  103  
  104  }
  105  }
  106  } // namespace booster::robot::light
  107  
  108  ---------------- light_control_client.hpp ----------------
  109  #pragma once
  110  
  111  #include <memory>
  112  
  113  #include <booster/robot/rpc/rpc_client.hpp>
  114  
  115  #include "light_control_api.hpp"
  116  
  117  namespace booster {
  118  namespace robot {
  119  namespace light {
  120  
  121  /**
  122   * @brief RPC client for robot LED lighting.
  123   * @note Supported model: K1 | T1 | T2
  124   * @note Availability is hardware/service dependent; a particular build may
  125   * not expose LED control.
  126   */
  127  class LightControlClient {
  128  public:
  129      /** @brief Constructs an uninitialized client. */
  130      LightControlClient() = default;
  131      ~LightControlClient() = default;
  132  
  133      /** @brief Connects to the default robot light service. */
  134      void Init();
  135  
  136      /** @brief Connects to a named robot's light service. */
  137      void Init(const std::string &robot_name);
  138      /**
  139       * @brief Send API request to B1 robot
  140       *
  141       * @param api_id API_ID, you can find the API_ID in b1_api_const.hpp
  142       * @param param API parameter
  143       *
  144       * @return 0 if success, otherwise return error code
  145       */
  146      /** @brief Sends a fire-and-forget light RPC. @return 0 on success. */
  147      int32_t SendApiRequest(LightApiId api_id, const std::string &param);
  148  
  149      /**
  150       * @brief Send API request to B1 robot with response
  151       *
  152       * @param api_id API_ID, you can find the API_ID in b1_api_const.hpp
  153       * @param param API parameter
  154       * @param resp [out] A reference to a Response object where the API's response will be stored.
  155       * This parameter is modified by the function to contain the result of the API call
  156       *
  157       * @return 0 if success, otherwise return error code
  158       */
  159      /** @brief Sends a light RPC and stores its response in @p resp. */
  160      int32_t SendApiRequestWithResponse(LightApiId api_id, const std::string &param, Response &resp);
  161  
  162      /**
  163       * @brief Set the color of the LED light
  164       *
  165       * @return 0 if success, otherwise return error code
  166       */
  167      /** @brief Sets one LED color using RGB components. */
  168      int32_t SetLEDLightColor(uint8_t r, uint8_t g, uint8_t b) {
  169          SetLEDLightColorParameter set_color(r, g, b);
  170          std::string param = set_color.ToJson().dump();
  171          return SendApiRequest(LightApiId::kSetLEDLightColor, param);
  172      }
  173  
  174      /** @brief Sets an ordered list of LED colors. */
  175      int32_t SetLEDLightColors(const std::vector<SetLEDLightColorParameter> &colors) {
  176          SetLEDLightColorsParameter set_colors(colors);
  177          std::string param = set_colors.ToJson().dump();
  178          return SendApiRequest(LightApiId::kSetLEDLightColors, param);
  179      }
  180  
  181      /**
  182       * @brief Stop the LED light
  183       *
  184       * @return 0 if success, otherwise return error code
  185       */
  186      /** @brief Stops the active LED-light control program. */
  187      int32_t StopLEDLightControl() {
  188          return SendApiRequest(LightApiId::kStopLEDLightControl, "");
  189      }
  190  
  191  private:
  192      std::shared_ptr<RpcClient> rpc_client_;
  193  };
  194  
  195  }
  196  }
  197  } // namespace booster::robot::light
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | ---------------- light_control_api.hpp ---------------- | Statement / continuation | Contributes ---------------- light_control_api.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | namespace light { | Statement / continuation | Contributes namespace light { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | /** @brief Light-control RPC identifiers. The service is hardware-dependent. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | enum class LightApiId { | Statement / continuation | Contributes enum class LightApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | kSetLEDLightColor = 2000,   ///&lt; Set all controlled LEDs to one color. | Configuration field | Sets kSetLEDLightColor to 2000, ///&lt; Set all controlled LEDs to one color.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | kStopLEDLightControl = 2001, ///&lt; Stop the active LED control request. | Configuration field | Sets kStopLEDLightControl to 2001, ///&lt; Stop the active LED control request.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | kSetLEDLightColors = 2002   ///&lt; Set an ordered color for each controlled LED. | Configuration field | Sets kSetLEDLightColors to 2002 ///&lt; Set an ordered color for each controlled LED.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | /** @brief RGB color for one LED channel (each component is 0..255). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | class SetLEDLightColorParameter { | Statement / continuation | Contributes class SetLEDLightColorParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | /** @brief Constructs black. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | SetLEDLightColorParameter() = default; | Statement / continuation | Contributes SetLEDLightColorParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | /** @brief Constructs a color from RGB components. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | SetLEDLightColorParameter(uint8_t r, uint8_t g, uint8_t b) : | Statement / continuation | Contributes SetLEDLightColorParameter(uint8_t r, uint8_t g, uint8_t b) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | r_(r), g_(g), b_(b) { | Statement / continuation | Contributes r_(r), g_(g), b_(b) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | /** @brief Constructs from a hexadecimal string such as `#RRGGBB`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | SetLEDLightColorParameter(const std::string &color) { | Statement / continuation | Contributes SetLEDLightColorParameter(const std::string &color) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | bool success = false; | Statement / continuation | Contributes bool success = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (color.size() == 7 && color[0] == '#') { | Statement / continuation | Contributes if (color.size() == 7 && color[0] == '#') { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | int r_val = std::stoi(color.substr(1, 2), nullptr, 16); | Statement / continuation | Contributes int r_val = std::stoi(color.substr(1, 2), nullptr, 16); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | int g_val = std::stoi(color.substr(3, 2), nullptr, 16); | Statement / continuation | Contributes int g_val = std::stoi(color.substr(3, 2), nullptr, 16); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | int b_val = std::stoi(color.substr(5, 2), nullptr, 16); | Statement / continuation | Contributes int b_val = std::stoi(color.substr(5, 2), nullptr, 16); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | r_ = static_cast&lt;uint8_t&gt;(r_val); | Configuration field | Sets r_ to static_cast&lt;uint8_t&gt;(r_val);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | g_ = static_cast&lt;uint8_t&gt;(g_val); | Configuration field | Sets g_ to static_cast&lt;uint8_t&gt;(g_val);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | b_ = static_cast&lt;uint8_t&gt;(b_val); | Configuration field | Sets b_ to static_cast&lt;uint8_t&gt;(b_val);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | success = true; | Configuration field | Sets success to true;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | } catch (const std::exception &e) { | Statement / continuation | Contributes } catch (const std::exception &e) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | success = false; | Configuration field | Sets success to false;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | /** @brief Loads `r`, `g` and `b` from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | r_ = json["r"]; | Configuration field | Sets r_ to json["r"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | g_ = json["g"]; | Configuration field | Sets g_ to json["g"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | b_ = json["b"]; | Configuration field | Sets b_ to json["b"];. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | /** @brief Serializes this color to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | json["r"] = r_; | Statement / continuation | Contributes json["r"] = r_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | json["g"] = g_; | Statement / continuation | Contributes json["g"] = g_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | json["b"] = b_; | Statement / continuation | Contributes json["b"] = b_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | uint8_t r_ = 0; | Statement / continuation | Contributes uint8_t r_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | uint8_t g_ = 0; | Statement / continuation | Contributes uint8_t g_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | uint8_t b_ = 0; | Statement / continuation | Contributes uint8_t b_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | /** @brief Ordered RGB colors for a multi-LED strip or array. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | class SetLEDLightColorsParameter { | Statement / continuation | Contributes class SetLEDLightColorsParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | SetLEDLightColorsParameter() = default; | Statement / continuation | Contributes SetLEDLightColorsParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | explicit SetLEDLightColorsParameter(const std::vector&lt;SetLEDLightColorParameter&gt; &colors) : | Statement / continuation | Contributes explicit SetLEDLightColorsParameter(const std::vector&lt;SetLEDLightColorParameter&gt; &colors) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | colors_(colors) { | Statement / continuation | Contributes colors_(colors) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | /** @brief Loads the `colors` array from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | void FromJson(nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | colors_.clear(); | Statement / continuation | Contributes colors_.clear(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | for (const auto &color_json : json["colors"]) { | Statement / continuation | Contributes for (const auto &color_json : json["colors"]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | auto item_json = color_json; | Statement / continuation | Contributes auto item_json = color_json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | SetLEDLightColorParameter color; | Statement / continuation | Contributes SetLEDLightColorParameter color; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | color.FromJson(item_json); | Statement / continuation | Contributes color.FromJson(item_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | colors_.push_back(color); | Statement / continuation | Contributes colors_.push_back(color); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | /** @brief Serializes the color array to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | json["colors"] = nlohmann::json::array(); | Statement / continuation | Contributes json["colors"] = nlohmann::json::array(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | for (const auto &color : colors_) { | Statement / continuation | Contributes for (const auto &color : colors_) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | json["colors"].push_back(color.ToJson()); | Statement / continuation | Contributes json["colors"].push_back(color.ToJson()); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | std::vector&lt;SetLEDLightColorParameter&gt; colors_; | Configuration field | Sets std to :vector&lt;SetLEDLightColorParameter&gt; colors_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | } // namespace booster::robot::light | Statement / continuation | Contributes } // namespace booster::robot::light to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | ---------------- light_control_client.hpp ---------------- | Statement / continuation | Contributes ---------------- light_control_client.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | #include "light_control_api.hpp" | Preprocessor directive | Applies #include "light_control_api.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | namespace light { | Statement / continuation | Contributes namespace light { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | * @brief RPC client for robot LED lighting. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | * @note Availability is hardware/service dependent; a particular build may | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | * not expose LED control. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | class LightControlClient { | Statement / continuation | Contributes class LightControlClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | /** @brief Constructs an uninitialized client. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | LightControlClient() = default; | Statement / continuation | Contributes LightControlClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | ~LightControlClient() = default; | Statement / continuation | Contributes ~LightControlClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | /** @brief Connects to the default robot light service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | /** @brief Connects to a named robot's light service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * @brief Send API request to B1 robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | * @param api_id API_ID, you can find the API_ID in b1_api_const.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | * @param param API parameter | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | /** @brief Sends a fire-and-forget light RPC. @return 0 on success. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | int32_t SendApiRequest(LightApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(LightApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | * @brief Send API request to B1 robot with response | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | * @param api_id API_ID, you can find the API_ID in b1_api_const.hpp | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | * @param param API parameter | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | * @param resp [out] A reference to a Response object where the API's response will be stored. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | * This parameter is modified by the function to contain the result of the API call | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | /** @brief Sends a light RPC and stores its response in @p resp. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | int32_t SendApiRequestWithResponse(LightApiId api_id, const std::string &param, Response &resp); | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(LightApiId api_id, const std::string &param, Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | * @brief Set the color of the LED light | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | /** @brief Sets one LED color using RGB components. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | int32_t SetLEDLightColor(uint8_t r, uint8_t g, uint8_t b) { | Statement / continuation | Contributes int32_t SetLEDLightColor(uint8_t r, uint8_t g, uint8_t b) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | SetLEDLightColorParameter set_color(r, g, b); | Statement / continuation | Contributes SetLEDLightColorParameter set_color(r, g, b); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | std::string param = set_color.ToJson().dump(); | Configuration field | Sets std to :string param = set_color.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | return SendApiRequest(LightApiId::kSetLEDLightColor, param); | Statement / continuation | Contributes return SendApiRequest(LightApiId::kSetLEDLightColor, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | /** @brief Sets an ordered list of LED colors. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | int32_t SetLEDLightColors(const std::vector&lt;SetLEDLightColorParameter&gt; &colors) { | Statement / continuation | Contributes int32_t SetLEDLightColors(const std::vector&lt;SetLEDLightColorParameter&gt; &colors) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | SetLEDLightColorsParameter set_colors(colors); | Statement / continuation | Contributes SetLEDLightColorsParameter set_colors(colors); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | std::string param = set_colors.ToJson().dump(); | Configuration field | Sets std to :string param = set_colors.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | return SendApiRequest(LightApiId::kSetLEDLightColors, param); | Statement / continuation | Contributes return SendApiRequest(LightApiId::kSetLEDLightColors, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * @brief Stop the LED light | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | * @return 0 if success, otherwise return error code | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 | /** @brief Stops the active LED-light control program. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | int32_t StopLEDLightControl() { | Statement / continuation | Contributes int32_t StopLEDLightControl() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | return SendApiRequest(LightApiId::kStopLEDLightControl, ""); | Statement / continuation | Contributes return SendApiRequest(LightApiId::kStopLEDLightControl, ""); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | } // namespace booster::robot::light | Statement / continuation | Contributes } // namespace booster::robot::light to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

