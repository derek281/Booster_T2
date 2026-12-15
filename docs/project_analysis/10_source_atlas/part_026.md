# Source atlas · Part 26

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_025.md) · [Next part](part_027.md)

<a id="f-b1f2e25c695826"></a>

#### 10.210 Booster_T2/assets/booster_assets/robots/K1/K1_locomotion.urdf

- Package and format — · xml · mode depends on caller. 1336 lines.
- Role K1 locomotion — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0" encoding="utf-8"?>
    2  <!-- This URDF was automatically created by SolidWorks to URDF Exporter! Originally created by Stephen Brawner (brawner@gmail.com) 
    3       Commit Version: 1.6.0-4-g7f85cfe  Build Version: 1.6.7995.38578
    4       For more information, please see http://wiki.ros.org/sw_urdf_exporter -->
    5  <robot
    6    name="K1">
    7  
    8    <!--mujoco>
    9      <compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/>
   10    </mujoco-->
   11    <!-- for convert to mujoco -->
   12    <!--link name="world"/>
   13    <joint name="world_joint" type="floating">
   14      <origin xyz="0 0 0"/>
   15      <parent link="world"/>
   16      <child link="Trunk"/>
   17    </joint-->
   18  
   19    <link
   20      name="trunk">
   21      <inertial>
   22        <origin
   23          xyz="-0.0043392 -0.00065534 0.065686"
   24          rpy="0 0 0" />
   25        <mass
   26          value="6.50" />
   27        <inertia
   28          ixx="0.096159"
   29          ixy="-0.000039"
   30          ixz="-0.002091"
   31          iyy="0.089512"
   32          iyz="-0.000567"
   33          izz="0.020187" />
   34      </inertial>
   35      <visual>
   36        <origin
   37          xyz="0 0 0"
   38          rpy="0 0 0" />
   39        <geometry>
   40          <mesh
   41            filename="meshes/Trunk.STL" />
   42        </geometry>
   43        <material
   44          name="">
   45          <color
   46            rgba="0.75294 0.75294 0.75294 1" />
   47        </material>
   48      </visual>
   49      <visual>
   50        <origin
   51          xyz="0 0 0"
   52          rpy="0 0 0" />
   53        <geometry>
   54          <mesh
   55            filename="meshes/K1logo.STL" />
   56        </geometry>
   57        <material
   58          name="">
   59          <color
   60            rgba="0.792156862745098 0.819607843137255 0.933333333333333 1" />
   61        </material>
   62      </visual>      
   63      <collision>
   64        <origin
   65          xyz="0 0 0.1"
   66          rpy="0 0 0" />
   67        <geometry>
   68          <box size="0.12 0.18 0.2" />
   69        </geometry>
   70      </collision>
   71      <collision>
   72        <origin
   73          xyz="0 0 -0.06"
   74          rpy="1.5708 0 0" />
   75        <geometry>
   76          <cylinder radius="0.05" length="0.1" />
   77        </geometry>
   78      </collision>
   79    </link>
   80    <link
   81      name="aahead_yaw_link">
   82      <inertial>
   83        <origin
   84          xyz="-0.00069503 -0.00038527 0.031688"
   85          rpy="0 0 0" />
   86        <mass
   87          value="0.30" />
   88        <inertia
   89          ixx="0.000429"
   90          ixy="-0.000002"
   91          ixz="-0.000006"
   92          iyy="0.000421"
   93          iyz="-0.000005"
   94          izz="0.000126" />
   95      </inertial>
   96      <visual>
   97        <origin
   98          xyz="0 0 0"
   99          rpy="0 0 0" />
  100        <geometry>
  101          <mesh
  102            filename="meshes/Head_1.STL" />
  103        </geometry>
  104        <material
  105          name="">
  106          <color
  107            rgba="0.75294 0.75294 0.75294 1" />
  108        </material>
  109      </visual>
  110      <collision>
  111        <origin
  112          xyz="0 0 0"
  113          rpy="0 0 0" />
  114        <geometry>
  115          <mesh
  116            filename="meshes/Head_1.STL" />
  117        </geometry>
  118      </collision>
  119    </link>
  120    <joint
  121      name="aahead_yaw_joint"
  122      type="fixed">
  123      <origin
  124        xyz="0.0056 0 0.2149"
  125        rpy="0 0 0" />
  126      <parent
  127        link="trunk" />
  128      <child
  129        link="aahead_yaw_link" />
  130      <axis
  131        xyz="0 0 1" />
  132      <limit
  133        lower="-1.012"
  134        upper="1.012"
  135        effort="6.0"
  136        velocity="7.85"
  137      />
  138    </joint>
  139    <link
  140      name="aahead_pitch_link">
  141      <inertial>
  142        <origin
  143          xyz="0.011042 -0.00092871 0.080698"
  144          rpy="0 0 0" />
  145        <mass
  146          value="0.70" />
  147        <inertia
  148          ixx="0.005927"
  149          ixy="-0.000012"
  150          ixz="0.000664"
  151          iyy="0.005776"
  152          iyz="-0.000033"
  153          izz="0.001807" />
  154      </inertial>
  155      <visual>
  156        <origin
  157          xyz="0 0 0"
  158          rpy="0 0 0" />
  159        <geometry>
  160          <mesh
  161            filename="meshes/Head_2.STL" />
  162        </geometry>
  163        <material
  164          name="">
  165          <color
  166            rgba="0.75294 0.75294 0.75294 1" />
  167        </material>
  168      </visual>
  169      <collision>
  170        <origin
  171          xyz="0 0 0"
  172          rpy="0 0 0" />
  173        <geometry>
  174          <mesh
  175            filename="meshes/Head_2.STL" />
  176        </geometry>
  177      </collision>
  178    </link>
  179    <joint
  180      name="aahead_pitch_joint"
  181      type="fixed">
  182      <origin
  183        xyz="0 0 0.033"
  184        rpy="0 0 0" />
  185      <parent
  186        link="aahead_yaw_link" />
  187      <child
  188        link="aahead_pitch_link" />
  189      <axis
  190        xyz="0 1 0" />
  191      <limit
  192        lower="-0.314"
  193        upper="0.794"
  194        effort="6.0"
  195        velocity="7.85"
  196      />
  197    </joint>
  198    <link
  199      name="aaleft_shoulder_pitch_link">
  200      <inertial>
  201        <origin
  202          xyz="-0.002701 0.062383 -0.011965"
  203          rpy="0 0 0" />
  204        <mass
  205          value="0.50" />
  206        <inertia
  207          ixx="0.002194"
  208          ixy="-0.000084"
  209          ixz="0.000017"
  210          iyy="0.000331"
  211          iyz="-0.000372"
  212          izz="0.002139" />
  213      </inertial>
  214      <visual>
  215        <origin
  216          xyz="0 0 0"
  217          rpy="0 0 0" />
  218        <geometry>
  219          <mesh
  220            filename="meshes/Left_Arm_1.STL" />
  221        </geometry>
  222        <material
  223          name="">
  224          <color
  225            rgba="0.75294 0.75294 0.75294 1" />
  226        </material>
  227      </visual>
  228    </link>
  229    <joint
  230      name="aaleft_shoulder_pitch_joint"
  231      type="fixed">
  232      <origin
  233        xyz="0 0.077 0.1845"
  234        rpy="0 0 0" />
  235      <parent
  236        link="trunk" />
  237      <child
  238        link="aaleft_shoulder_pitch_link" />
  239      <axis
  240        xyz="0 1 0" />
  241      <limit
  242        lower="-2.932"
  243        upper="1.196"
  244        effort="14.0"
  245        velocity="33.51"
  246      />
  247    </joint>
  248    <link
  249      name="left_shoulder_roll_link">
  250      <inertial>
  251        <origin
  252          xyz="0.01729 0.018221 -4.329E-05"
  253          rpy="0 0 0" />
  254        <mass
  255          value="0.09" />
  256        <inertia
  257          ixx="0.000092"
  258          ixy="0.000009"
  259          ixz="0.000000"
  260          iyy="0.000068"
  261          iyz="0.000000"
  262          izz="0.000113" />
  263      </inertial>
  264      <visual>
  265        <origin
  266          xyz="0 0 0"
  267          rpy="0 0 0" />
  268        <geometry>
  269          <mesh
  270            filename="meshes/Left_Arm_2.STL" />
  271        </geometry>
  272        <material
  273          name="">
  274          <color
  275            rgba="0.75294 0.75294 0.75294 1" />
  276        </material>
  277      </visual>
  278      <collision>
  279        <origin
  280          xyz="-0.007 0 0"
  281          rpy="0 1.5708 0" />
  282        <geometry>
  283          <cylinder radius="0.035" length="0.068" />
  284        </geometry>
  285      </collision>
  286    </link>
  287    <joint
  288      name="left_shoulder_roll_joint"
  289      type="fixed">
  290      <origin
  291        xyz="0.0025 0.068 -0.0135"
  292        rpy="0 0 0" />
  293      <parent
  294        link="aaleft_shoulder_pitch_link" />
  295      <child
  296        link="left_shoulder_roll_link" />
  297      <axis
  298        xyz="1 0 0" />
  299      <limit
  300        lower="-1.642"
  301        upper="1.629"
  302        effort="14.0"
  303        velocity="33.51"
  304      />
  305    </joint>
  306    <link
  307      name="left_elbow_pitch_link">
  308      <inertial>
  309        <origin
  310          xyz="-0.0003979 0.072617 -0.00066218"
  311          rpy="0 0 0" />
  312        <mass
  313          value="0.80" />
  314        <inertia
  315          ixx="0.006069"
  316          ixy="-0.000017"
  317          ixz="-0.000001"
  318          iyy="0.000387"
  319          iyz="-0.000079"
  320          izz="0.006067" />
  321      </inertial>
  322      <visual>
  323        <origin
  324          xyz="0 0 0"
  325          rpy="0 0 0" />
  326        <geometry>
  327          <mesh
  328            filename="meshes/Left_Arm_3.STL" />
  329        </geometry>
  330        <material
  331          name="">
  332          <color
  333            rgba="0.75294 0.75294 0.75294 1" />
  334        </material>
  335      </visual>
  336      <collision>
  337        <origin
  338          xyz="0 0 0"
  339          rpy="0 0 0" />
  340        <geometry>
  341          <mesh
  342            filename="meshes/Left_Arm_3.STL" />
  343        </geometry>
  344      </collision>
  345    </link>
  346    <joint
  347      name="left_elbow_pitch_joint"
  348      type="fixed">
  349      <origin
  350        xyz="0 0.044428 0"
  351        rpy="0 0 0" />
  352      <parent
  353        link="left_shoulder_roll_link" />
  354      <child
  355        link="left_elbow_pitch_link" />
  356      <axis
  357        xyz="0 1 0" />
  358      <limit
  359        lower="-1.885"
  360        upper="1.885"
  361        effort="14.0"
  362        velocity="33.51"
  363      />
  364    </joint>
  365    <link
  366      name="left_elbow_yaw_link">
  367      <inertial>
  368        <origin
  369          xyz="-0.0015751 0.084637 0.0087033"
  370          rpy="0 0 0" />
  371        <mass
  372          value="0.19" />
  373        <inertia
  374          ixx="0.002056"
  375          ixy="-0.000007"
  376          ixz="-0.000002"
  377          iyy="0.000082"
  378          iyz="0.000031"
  379          izz="0.002029" />
  380      </inertial>
  381      <visual>
  382        <origin
  383          xyz="0 0 0"
  384          rpy="0 0 0" />
  385        <geometry>
  386          <mesh
  387            filename="meshes/Left_Arm_4.STL" />
  388        </geometry>
  389        <material
  390          name="">
  391          <color
  392            rgba="0.75294 0.75294 0.75294 1" />
  393        </material>
  394      </visual>
  395      <collision>
  396        <origin
  397          xyz="0 0 0"
  398          rpy="0 0 0" />
  399        <geometry>
  400          <mesh
  401            filename="meshes/Left_Arm_4.STL" />
  402        </geometry>
  403      </collision>
  404    </link>
  405    <joint
  406      name="left_elbow_yaw_joint"
  407      type="fixed">
  408      <origin
  409        xyz="0 0.1215 0"
  410        rpy="0 0 0" />
  411      <parent
  412        link="left_elbow_pitch_link" />
  413      <child
  414        link="left_elbow_yaw_link" />
  415      <axis
  416        xyz="0 0 1" />
  417      <limit
  418        lower="-2.242"
  419        upper="0.816"
  420        effort="14.0"
  421        velocity="33.51"
  422      />
  423    </joint>
  424  
  425    <link
  426      name="aaright_shoulder_pitch_link">
  427      <inertial>
  428        <origin
  429          xyz="-0.0026302 -0.06251 -0.01199"
  430          rpy="0 0 0" />
  431        <mass
  432          value="0.50" />
  433        <inertia
  434          ixx="0.002200"
  435          ixy="0.000082"
  436          ixz="0.000017"
  437          iyy="0.000332"
  438          iyz="0.000373"
  439          izz="0.002145" />
  440      </inertial>
  441      <visual>
  442        <origin
  443          xyz="0 0 0"
  444          rpy="0 0 0" />
  445        <geometry>
  446          <mesh
  447            filename="meshes/Right_Arm_1.STL" />
  448        </geometry>
  449        <material
  450          name="">
  451          <color
  452            rgba="0.75294 0.75294 0.75294 1" />
  453        </material>
  454      </visual>
  455    </link>
  456    <joint
  457      name="aaright_shoulder_pitch_joint"
  458      type="fixed">
  459      <origin
  460        xyz="0 -0.077 0.1845"
  461        rpy="0 0 0" />
  462      <parent
  463        link="trunk" />
  464      <child
  465        link="aaright_shoulder_pitch_link" />
  466      <axis
  467        xyz="0 1 0" />
  468      <limit
  469        lower="-2.932"
  470        upper="1.196"
  471        effort="14.0"
  472        velocity="33.51"
  473      />
  474    </joint>
  475    <link
  476      name="right_shoulder_roll_link">
  477      <inertial>
  478        <origin
  479          xyz="0.017229 -0.018428 4.3784E-05"
  480          rpy="0 0 0" />
  481        <mass
  482          value="0.09" />
  483        <inertia
  484          ixx="0.000092"
  485          ixy="-0.000009"
  486          ixz="0.000000"
  487          iyy="0.000068"
  488          iyz="0.000000"
  489          izz="0.000113" />
  490      </inertial>
  491      <visual>
  492        <origin
  493          xyz="0 0 0"
  494          rpy="0 0 0" />
  495        <geometry>
  496          <mesh
  497            filename="meshes/Right_Arm_2.STL" />
  498        </geometry>
  499        <material
  500          name="">
  501          <color
  502            rgba="0.75294 0.75294 0.75294 1" />
  503        </material>
  504      </visual>
  505      <collision>
  506        <origin
  507          xyz="-0.007 0 0"
  508          rpy="0 1.5708 0" />
  509        <geometry>
  510          <cylinder radius="0.035" length="0.068" />
  511        </geometry>
  512      </collision>
  513    </link>
  514    <joint
  515      name="right_shoulder_roll_joint"
  516      type="fixed">
  517      <origin
  518        xyz="0.0025 -0.068 -0.0135"
  519        rpy="0 0 0" />
  520      <parent
  521        link="aaright_shoulder_pitch_link" />
  522      <child
  523        link="right_shoulder_roll_link" />
  524      <axis
  525        xyz="1 0 0" />
  526      <limit
  527        lower="-1.642"
  528        upper="1.629"
  529        effort="14.0"
  530        velocity="33.51"
  531      />
  532    </joint>
  533    <link
  534      name="right_elbow_pitch_link">
  535      <inertial>
  536        <origin
  537          xyz="-0.00039919 -0.072601 -0.00065629"
  538          rpy="0 0 0" />
  539        <mass
  540          value="0.80" />
  541        <inertia
  542          ixx="0.006070"
  543          ixy="0.000017"
  544          ixz="-0.000001"
  545          iyy="0.000388"
  546          iyz="0.000079"
  547          izz="0.006068" />
  548      </inertial>
  549      <visual>
  550        <origin
  551          xyz="0 0 0"
  552          rpy="0 0 0" />
  553        <geometry>
  554          <mesh
  555            filename="meshes/Right_Arm_3.STL" />
  556        </geometry>
  557        <material
  558          name="">
  559          <color
  560            rgba="0.75294 0.75294 0.75294 1" />
  561        </material>
  562      </visual>
  563      <collision>
  564        <origin
  565          xyz="0 0 0"
  566          rpy="0 0 0" />
  567        <geometry>
  568          <mesh
  569            filename="meshes/Right_Arm_3.STL" />
  570        </geometry>
  571      </collision>
  572    </link>
  573    <joint
  574      name="right_elbow_pitch_joint"
  575      type="fixed">
  576      <origin
  577        xyz="0 -0.044428 0"
  578        rpy="0 0 0" />
  579      <parent
  580        link="right_shoulder_roll_link" />
  581      <child
  582        link="right_elbow_pitch_link" />
  583      <axis
  584        xyz="0 1 0" />
  585      <limit
  586        lower="-1.885"
  587        upper="1.885"
  588        effort="14.0"
  589        velocity="33.51"
  590      />
  591    </joint>
  592    <link
  593      name="right_elbow_yaw_link">
  594      <inertial>
  595        <origin
  596          xyz="-0.0015177 -0.084536 0.0086733"
  597          rpy="0 0 0" />
  598        <mass
  599          value="0.19" />
  600        <inertia
  601          ixx="0.002056"
  602          ixy="0.000005"
  603          ixz="-0.000002"
  604          iyy="0.000082"
  605          iyz="-0.000031"
  606          izz="0.002030" />
  607      </inertial>
  608      <visual>
  609        <origin
  610          xyz="0 0 0"
  611          rpy="0 0 0" />
  612        <geometry>
  613          <mesh
  614            filename="meshes/Right_Arm_4.STL" />
  615        </geometry>
  616        <material
  617          name="">
  618          <color
  619            rgba="0.75294 0.75294 0.75294 1" />
  620        </material>
  621      </visual>
  622      <collision>
  623        <origin
  624          xyz="0 0 0"
  625          rpy="0 0 0" />
  626        <geometry>
  627          <mesh
  628            filename="meshes/Right_Arm_4.STL" />
  629        </geometry>
  630      </collision>
  631    </link>
  632    <joint
  633      name="right_elbow_yaw_joint"
  634      type="fixed">
  635      <origin
  636        xyz="0 -0.1215 0"
  637        rpy="0 0 0" />
  638      <parent
  639        link="right_elbow_pitch_link" />
  640      <child
  641        link="right_elbow_yaw_link" />
  642      <axis
  643        xyz="0 0 1" />
  644      <limit
  645        lower="-0.816"
  646        upper="2.242"
  647        effort="14.0"
  648        velocity="33.51"
  649      />
  650    </joint>
  651  
  652    <link
  653      name="left_hip_pitch_link">
  654      <inertial>
  655        <origin
  656          xyz="-0.010093 -0.0019934 -0.024713"
  657          rpy="0 0 0" />
  658        <mass
  659          value="0.69" />
  660        <inertia
  661          ixx="0.000781"
  662          ixy="0.000004"
  663          ixz="0.000167"
  664          iyy="0.000987"
  665          iyz="0.000008"
  666          izz="0.000604" />
  667      </inertial>
  668      <visual>
  669        <origin
  670          xyz="0 0 0"
  671          rpy="0 0 0" />
  672        <geometry>
  673          <mesh
  674            filename="meshes/Left_Hip_Pitch.STL" />
  675        </geometry>
  676        <material
  677          name="">
  678          <color
  679            rgba="0.75294 0.75294 0.75294 1" />
  680        </material>
  681      </visual>
  682    </link>
  683    <joint
  684      name="left_hip_pitch_joint"
  685      type="revolute">
  686      <origin
  687        xyz="0 0.096 -0.077"
  688        rpy="0 0 0" />
  689      <parent
  690        link="trunk" />
  691      <child
  692        link="left_hip_pitch_link" />
  693      <axis
  694        xyz="0 1 0" />
  695      <limit
  696        lower="-2.958"
  697        upper="2.226"
  698        effort="68.0"
  699        velocity="14.66"
  700      />
  701    </joint>
  702    <link
  703      name="left_hip_roll_link">
  704      <inertial>
  705        <origin
  706          xyz="0.023585 0.000049 -0.024996"
  707          rpy="0 0 0" />
  708        <mass
  709          value="0.13" />
  710        <inertia
  711          ixx="0.000191"
  712          ixy="0.000000"
  713          ixz="-0.000048"
  714          iyy="0.000262"
  715          iyz="0.000000"
  716          izz="0.000150" />
  717      </inertial>
  718      <visual>
  719        <origin
  720          xyz="0 0 0"
  721          rpy="0 0 0" />
  722        <geometry>
  723          <mesh
  724            filename="meshes/Left_Hip_Roll.STL" />
  725        </geometry>
  726        <material
  727          name="">
  728          <color
  729            rgba="0.75294 0.75294 0.75294 1" />
  730        </material>
  731      </visual>
  732      <collision>
  733        <origin
  734          xyz="0 0 0"
  735          rpy="0 1.5708 0" />
  736        <geometry>
  737          <cylinder radius="0.036" length="0.094" />
  738        </geometry>
  739      </collision>
  740    </link>
  741    <joint
  742      name="left_hip_roll_joint"
  743      type="revolute">
  744      <origin
  745        xyz="0 0 -0.026"
  746        rpy="0 0 0" />
  747      <parent
  748        link="left_hip_pitch_link" />
  749      <child
  750        link="left_hip_roll_link" />
  751      <axis
  752        xyz="1 0 0" />
  753      <limit
  754        lower="-0.375"
  755        upper="1.536"
  756        effort="43.0"
  757        velocity="12.57"
  758      />
  759    </joint>
  760    <link
  761      name="left_hip_yaw_link">
  762      <inertial>
  763        <origin
  764          xyz="-0.0084744 -0.0040494 -0.087906"
  765          rpy="0 0 0" />
  766        <mass
  767          value="1.65" />
  768        <inertia
  769          ixx="0.015786"
  770          ixy="0.000096"
  771          ixz="0.001546"
  772          iyy="0.016140"
  773          iyz="0.000745"
  774          izz="0.001551" />
  775      </inertial>
  776      <visual>
  777        <origin
  778          xyz="0 0 0"
  779          rpy="0 0 0" />
  780        <geometry>
  781          <mesh
  782            filename="meshes/Left_Hip_Yaw.STL" />
  783        </geometry>
  784        <material
  785          name="">
  786          <color
  787            rgba="0.75294 0.75294 0.75294 1" />
  788        </material>
  789      </visual>
  790      <collision>
  791        <origin
  792          xyz="0 0 -0.03"
  793          rpy="0 0 0" />
  794        <geometry>
  795          <cylinder radius="0.04" length="0.066" />
  796        </geometry>
  797      </collision>
  798    </link>
  799    <joint
  800      name="left_hip_yaw_joint"
  801      type="revolute">
  802      <origin
  803        xyz="0.012 0 -0.0485"
  804        rpy="0 0 0" />
  805      <parent
  806        link="left_hip_roll_link" />
  807      <child
  808        link="left_hip_yaw_link" />
  809      <axis
  810        xyz="0 0 1" />
  811      <limit
  812        lower="-1.012"
  813        upper="1.012"
  814        effort="38.3"
  815        velocity="17.59"
  816      />
  817    </joint>
  818    <link
  819      name="left_knee_pitch_link">
  820      <inertial>
  821        <origin
  822          xyz="-0.00081083 0.0031459 -0.10922"
  823          rpy="0 0 0" />
  824        <mass
  825          value="1.50" />
  826        <inertia
  827          ixx="0.023681"
  828          ixy="0.000035"
  829          ixz="0.000222"
  830          iyy="0.023670"
  831          iyz="-0.000105"
  832          izz="0.001240" />
  833      </inertial>
  834      <visual>
  835        <origin
  836          xyz="0 0 0"
  837          rpy="0 0 0" />
  838        <geometry>
  839          <mesh
  840            filename="meshes/Left_Shank.STL" />
  841        </geometry>
  842        <material
  843          name="">
  844          <color
  845            rgba="0.75294 0.75294 0.75294 1" />
  846        </material>
  847      </visual>
  848      <collision>
  849        <origin
  850          xyz="0 0 0"
  851          rpy="1.5708 0 0" />
  852        <geometry>
  853          <cylinder radius="0.045" length="0.07" />
  854        </geometry>
  855      </collision>
  856      <collision>
  857        <origin
  858          xyz="0 0 -0.13"
  859          rpy="0 0 0" />
  860        <geometry>
  861          <box size="0.06 0.06 0.10" />
  862        </geometry>
  863      </collision>
  864    </link>
  865    <joint
  866      name="left_knee_pitch_joint"
  867      type="revolute">
  868      <origin
  869        xyz="-0.014 0 -0.117"
  870        rpy="0 0 0" />
  871      <parent
  872        link="left_hip_yaw_link" />
  873      <child
  874        link="left_knee_pitch_link" />
  875      <axis
  876        xyz="0 1 0" />
  877      <limit
  878        lower="0."
  879        upper="2.321"
  880        effort="112.0"
  881        velocity="12.57"
  882      />
  883    </joint>
  884    <link
  885      name="left_ankle_pitch_link">
  886      <inertial>
  887        <origin
  888          xyz="0.000000 0.000000 0.000000"
  889          rpy="0 0 0" />
  890        <mass
  891          value="0.039" />
  892        <inertia
  893          ixx="0.000002"
  894          ixy="0.000000"
  895          ixz="0.000000"
  896          iyy="0.000004"
  897          iyz="0.000000"
  898          izz="0.000004" />
  899      </inertial>
  900      <visual>
  901        <origin
  902          xyz="0 0 0"
  903          rpy="0 0 0" />
  904        <geometry>
  905          <mesh
  906            filename="meshes/Left_Ankle_Cross.STL" />
  907        </geometry>
  908        <material
  909          name="">
  910          <color
  911            rgba="0.75294 0.75294 0.75294 1" />
  912        </material>
  913      </visual>
  914    </link>
  915    <joint
  916      name="left_ankle_pitch_joint"
  917      type="revolute">
  918      <origin
  919        xyz="0.00019706 0.0002 -0.24519"
  920        rpy="0 0 0" />
  921      <parent
  922        link="left_knee_pitch_link" />
  923      <child
  924        link="left_ankle_pitch_link" />
  925      <axis
  926        xyz="0 1 0" />
  927      <limit
  928        lower="-0.87"
  929        upper="0.345"
  930        effort="38.3"
  931        velocity="17.59"
  932      />
  933    </joint>
  934    <link
  935      name="left_ankle_roll_link">
  936      <inertial>
  937        <origin
  938          xyz="0.011662 0.000244 -0.014364"
  939          rpy="0 0 0" />
  940        <mass
  941          value="0.494" />
  942        <inertia
  943          ixx="0.000261"
  944          ixy="0.0000003"
  945          ixz="-0.000115"
  946          iyy="0.001170"
  947          iyz="-0.0000002"
  948          izz="0.001213" />
  949      </inertial>
  950      <visual>
  951        <origin
  952          xyz="0 0 0"
  953          rpy="0 0 0" />
  954        <geometry>
  955          <mesh
  956            filename="meshes/Left_Foot.STL" />
  957        </geometry>
  958        <material
  959          name="">
  960          <color
  961            rgba="0.75294 0.75294 0.75294 1" />
  962        </material>
  963      </visual>
  964      <collision>
  965        <origin
  966          xyz="0 0 0"
  967          rpy="0 0 0" />
  968        <geometry>
  969          <mesh
  970            filename="meshes/Left_Foot.STL" />
  971        </geometry>
  972      </collision>
  973    </link>
  974    <joint
  975      name="left_ankle_roll_joint"
  976      type="revolute">
  977      <origin
  978        xyz="0 0 0"
  979        rpy="0 0 0" />
  980      <parent
  981        link="left_ankle_pitch_link" />
  982      <child
  983        link="left_ankle_roll_link" />
  984      <axis
  985        xyz="1 0 0" />
  986      <limit
  987        lower="-0.345"
  988        upper="0.345"
  989        effort="38.3"
  990        velocity="17.59"
  991      />
  992    </joint>
  993  
  994    <link
  995      name="right_hip_pitch_link">
  996      <inertial>
  997        <origin
  998          xyz="-0.010065 0.0020086 -0.024739"
  999          rpy="0 0 0" />
 1000        <mass
 1001          value="0.69" />
 1002        <inertia
 1003          ixx="0.000782"
 1004          ixy="-0.000004"
 1005          ixz="0.000166"
 1006          iyy="0.000988"
 1007          iyz="-0.000009"
 1008          izz="0.000604" />
 1009      </inertial>
 1010      <visual>
 1011        <origin
 1012          xyz="0 0 0"
 1013          rpy="0 0 0" />
 1014        <geometry>
 1015          <mesh
 1016            filename="meshes/Right_Hip_Pitch.STL" />
 1017        </geometry>
 1018        <material
 1019          name="">
 1020          <color
 1021            rgba="0.75294 0.75294 0.75294 1" />
 1022        </material>
 1023      </visual>
 1024    </link>
 1025    <joint
 1026      name="right_hip_pitch_joint"
 1027      type="revolute">
 1028      <origin
 1029        xyz="0 -0.096 -0.077"
 1030        rpy="0 0 0" />
 1031      <parent
 1032        link="trunk" />
 1033      <child
 1034        link="right_hip_pitch_link" />
 1035      <axis
 1036        xyz="0 1 0" />
 1037      <limit
 1038        lower="-2.958"
 1039        upper="2.226"
 1040        effort="68.0"
 1041        velocity="14.66"
 1042      />
 1043    </joint>
 1044    <link
 1045      name="right_hip_roll_link">
 1046      <inertial>
 1047        <origin
 1048          xyz="0.023585 0.000049 -0.024996"
 1049          rpy="0 0 0" />
 1050        <mass
 1051          value="0.13" />
 1052        <inertia
 1053          ixx="0.000191"
 1054          ixy="0.000000"
 1055          ixz="-0.000048"
 1056          iyy="0.000262"
 1057          iyz="0.000000"
 1058          izz="0.000150" />
 1059      </inertial>
 1060      <visual>
 1061        <origin
 1062          xyz="0 0 0"
 1063          rpy="0 0 0" />
 1064        <geometry>
 1065          <mesh
 1066            filename="meshes/Right_Hip_Roll.STL" />
 1067        </geometry>
 1068        <material
 1069          name="">
 1070          <color
 1071            rgba="0.75294 0.75294 0.75294 1" />
 1072        </material>
 1073      </visual>
 1074      <collision>
 1075        <origin
 1076          xyz="0 0 0"
 1077          rpy="0 1.5708 0" />
 1078        <geometry>
 1079          <cylinder radius="0.036" length="0.094" />
 1080        </geometry>
 1081      </collision>
 1082    </link>
 1083    <joint
 1084      name="right_hip_roll_joint"
 1085      type="revolute">
 1086      <origin
 1087        xyz="0 0 -0.026"
 1088        rpy="0 0 0" />
 1089      <parent
 1090        link="right_hip_pitch_link" />
 1091      <child
 1092        link="right_hip_roll_link" />
 1093      <axis
 1094        xyz="1 0 0" />
 1095      <limit
 1096        lower="-1.536"
 1097        upper="0.375"
 1098        effort="43.0"
 1099        velocity="12.57"
 1100    />
 1101    </joint>
 1102    <link
 1103      name="right_hip_yaw_link">
 1104      <inertial>
 1105        <origin
 1106          xyz="-0.008475 0.0040392 -0.087906"
 1107          rpy="0 0 0" />
 1108        <mass
 1109          value="1.65" />
 1110        <inertia
 1111          ixx="0.015786"
 1112          ixy="-0.000096"
 1113          ixz="0.001546"
 1114          iyy="0.016140"
 1115          iyz="-0.000745"
 1116          izz="0.001551" />
 1117      </inertial>
 1118      <visual>
 1119        <origin
 1120          xyz="0 0 0"
 1121          rpy="0 0 0" />
 1122        <geometry>
 1123          <mesh
 1124            filename="meshes/Right_Hip_Yaw.STL" />
 1125        </geometry>
 1126        <material
 1127          name="">
 1128          <color
 1129            rgba="0.75294 0.75294 0.75294 1" />
 1130        </material>
 1131      </visual>
 1132      <collision>
 1133        <origin
 1134          xyz="0 0 -0.03"
 1135          rpy="0 0 0" />
 1136        <geometry>
 1137          <cylinder radius="0.04" length="0.066" />
 1138        </geometry>
 1139      </collision>
 1140    </link>
 1141    <joint
 1142      name="right_hip_yaw_joint"
 1143      type="revolute">
 1144      <origin
 1145        xyz="0.012 0 -0.0485"
 1146        rpy="0 0 0" />
 1147      <parent
 1148        link="right_hip_roll_link" />
 1149      <child
 1150        link="right_hip_yaw_link" />
 1151      <axis
 1152        xyz="0 0 1" />
 1153      <limit
 1154        lower="-1.012"
 1155        upper="1.012"
 1156        effort="38.3"
 1157        velocity="17.59"
 1158      />
 1159    </joint>
 1160    <link
 1161      name="right_knee_pitch_link">
 1162      <inertial>
 1163        <origin
 1164          xyz="-0.000805 -0.003146 -0.109215"
 1165          rpy="0 0 0" />
 1166        <mass
 1167          value="1.50" />
 1168        <inertia
 1169          ixx="0.023681"
 1170          ixy="-0.000035"
 1171          ixz="0.000221"
 1172          iyy="0.023670"
 1173          iyz="0.000105"
 1174          izz="0.001240" />
 1175      </inertial>
 1176      <visual>
 1177        <origin
 1178          xyz="0 0 0"
 1179          rpy="0 0 0" />
 1180        <geometry>
 1181          <mesh
 1182            filename="meshes/Right_Shank.STL" />
 1183        </geometry>
 1184        <material
 1185          name="">
 1186          <color
 1187            rgba="0.75294 0.75294 0.75294 1" />
 1188        </material>
 1189      </visual>
 1190      <collision>
 1191        <origin
 1192          xyz="0 0 0"
 1193          rpy="1.5708 0 0" />
 1194        <geometry>
 1195          <cylinder radius="0.045" length="0.07" />
 1196        </geometry>
 1197      </collision>
 1198      <collision>
 1199        <origin
 1200          xyz="0 0 -0.13"
 1201          rpy="0 0 0" />
 1202        <geometry>
 1203          <box size="0.06 0.06 0.1" />
 1204        </geometry>
 1205      </collision>
 1206    </link>
 1207    <joint
 1208      name="right_knee_pitch_joint"
 1209      type="revolute">
 1210      <origin
 1211        xyz="-0.014 0 -0.117"
 1212        rpy="0 0 0" />
 1213      <parent
 1214        link="right_hip_yaw_link" />
 1215      <child
 1216        link="right_knee_pitch_link" />
 1217      <axis
 1218        xyz="0 1 0" />
 1219      <limit
 1220        lower="0."
 1221        upper="2.321"
 1222        effort="112.0"
 1223        velocity="12.57"
 1224      />
 1225    </joint>
 1226    <link
 1227      name="right_ankle_pitch_link">
 1228      <inertial>
 1229        <origin
 1230          xyz="0.000000 0.000000 0.000000"
 1231          rpy="0 0 0" />
 1232        <mass
 1233          value="0.039" />
 1234        <inertia
 1235          ixx="0.000002"
 1236          ixy="0.000000"
 1237          ixz="0.000000"
 1238          iyy="0.000004"
 1239          iyz="0.000000"
 1240          izz="0.000004" />
 1241      </inertial>
 1242      <visual>
 1243        <origin
 1244          xyz="0 0 0"
 1245          rpy="0 0 0" />
 1246        <geometry>
 1247          <mesh
 1248            filename="meshes/Right_Ankle_Cross.STL" />
 1249        </geometry>
 1250        <material
 1251          name="">
 1252          <color
 1253            rgba="0.75294 0.75294 0.75294 1" />
 1254        </material>
 1255      </visual>
 1256    </link>
 1257    <joint
 1258      name="right_ankle_pitch_joint"
 1259      type="revolute">
 1260      <origin
 1261        xyz="0.00019706 -0.0002 -0.24519"
 1262        rpy="0 0 0" />
 1263      <parent
 1264        link="right_knee_pitch_link" />
 1265      <child
 1266        link="right_ankle_pitch_link" />
 1267      <axis
 1268        xyz="0 1 0" />
 1269      <limit
 1270        lower="-0.87"
 1271        upper="0.345"
 1272        effort="38.3"
 1273        velocity="17.59"
 1274      />
 1275    </joint>
 1276    <link
 1277      name="right_ankle_roll_link">
 1278      <inertial>
 1279        <origin
 1280          xyz="0.011662 -0.000244 -0.014364"
 1281          rpy="0 0 0" />
 1282        <mass
 1283          value="0.494" />
 1284        <inertia
 1285          ixx="0.000261"
 1286          ixy="-0.0000003"
 1287          ixz="-0.000115"
 1288          iyy="0.001170"
 1289          iyz="0.0000002"
 1290          izz="0.001213" />
 1291      </inertial>
 1292      <visual>
 1293        <origin
 1294          xyz="0 0 0"
 1295          rpy="0 0 0" />
 1296        <geometry>
 1297          <mesh
 1298            filename="meshes/Right_Foot.STL" />
 1299        </geometry>
 1300        <material
 1301          name="">
 1302          <color
 1303            rgba="0.75294 0.75294 0.75294 1" />
 1304        </material>
 1305      </visual>
 1306      <collision>
 1307        <origin
 1308          xyz="0 0 0"
 1309          rpy="0 0 0" />
 1310        <geometry>
 1311          <mesh
 1312            filename="meshes/Right_Foot.STL" />
 1313        </geometry>
 1314      </collision>
 1315    </link>
 1316    <joint
 1317      name="right_ankle_roll_joint"
 1318      type="revolute">
 1319      <origin
 1320        xyz="0 0 0"
 1321        rpy="0 0 0" />
 1322      <parent
 1323        link="right_ankle_pitch_link" />
 1324      <child
 1325        link="right_ankle_roll_link" />
 1326      <axis
 1327        xyz="1 0 0" />
 1328      <limit
 1329        lower="-0.345"
 1330        upper="0.345"
 1331        effort="38.3"
 1332        velocity="17.59"
 1333      />
 1334    </joint>
 1335   
 1336  </robot>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0" encoding="utf-8"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0" encoding="utf-8"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;!-- This URDF was automatically created by SolidWorks to URDF Exporter! Originally created by Stephen Brawner (brawner@gmail.com) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | Commit Version: 1.6.0-4-g7f85cfe  Build Version: 1.6.7995.38578 | Statement / continuation | Contributes Commit Version: 1.6.0-4-g7f85cfe Build Version: 1.6.7995.38578 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; | Statement / continuation | Contributes For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | &lt;robot | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 6 | name="K1"&gt; | Configuration field | Sets name to "K1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | &lt;!--mujoco&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | &lt;compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 10 | &lt;/mujoco--&gt; | Markup element | Defines or closes the mujoco-- element. | Parsed by the owning manifest, model or markup loader. | mujoco-- |
| 11 | &lt;!-- for convert to mujoco --&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | &lt;!--link name="world"/&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | &lt;joint name="world_joint" type="floating"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 14 | &lt;origin xyz="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 15 | &lt;parent link="world"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 16 | &lt;child link="Trunk"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 17 | &lt;/joint--&gt; | Markup element | Defines or closes the joint-- element. | Parsed by the owning manifest, model or markup loader. | joint-- |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 20 | name="trunk"&gt; | Configuration field | Sets name to "trunk"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 22 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 23 | xyz="-0.0043392 -0.00065534 0.065686" | Configuration field | Sets xyz to "-0.0043392 -0.00065534 0.065686". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 26 | value="6.50" /&gt; | Configuration field | Sets value to "6.50" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 28 | ixx="0.096159" | Configuration field | Sets ixx to "0.096159". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | ixy="-0.000039" | Configuration field | Sets ixy to "-0.000039". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | ixz="-0.002091" | Configuration field | Sets ixz to "-0.002091". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | iyy="0.089512" | Configuration field | Sets iyy to "0.089512". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | iyz="-0.000567" | Configuration field | Sets iyz to "-0.000567". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | izz="0.020187" /&gt; | Configuration field | Sets izz to "0.020187" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 35 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 36 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 37 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 40 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 41 | filename="meshes/Trunk.STL" /&gt; | Configuration field | Sets filename to "meshes/Trunk.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 43 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 44 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 46 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 48 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 49 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 50 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 51 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 54 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 55 | filename="meshes/K1logo.STL" /&gt; | Configuration field | Sets filename to "meshes/K1logo.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 57 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 58 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 60 | rgba="0.792156862745098 0.819607843137255 0.933333333333333 1" /&gt; | Configuration field | Sets rgba to "0.792156862745098 0.819607843137255 0.933333333333333 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 62 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 63 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 64 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 65 | xyz="0 0 0.1" | Configuration field | Sets xyz to "0 0 0.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 68 | &lt;box size="0.12 0.18 0.2" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 69 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 70 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 71 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 72 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 73 | xyz="0 0 -0.06" | Configuration field | Sets xyz to "0 0 -0.06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 76 | &lt;cylinder radius="0.05" length="0.1" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 77 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 78 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 79 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 80 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 81 | name="aahead_yaw_link"&gt; | Configuration field | Sets name to "aahead_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 83 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 84 | xyz="-0.00069503 -0.00038527 0.031688" | Configuration field | Sets xyz to "-0.00069503 -0.00038527 0.031688". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 87 | value="0.30" /&gt; | Configuration field | Sets value to "0.30" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 89 | ixx="0.000429" | Configuration field | Sets ixx to "0.000429". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | ixy="-0.000002" | Configuration field | Sets ixy to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | ixz="-0.000006" | Configuration field | Sets ixz to "-0.000006". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | iyy="0.000421" | Configuration field | Sets iyy to "0.000421". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | iyz="-0.000005" | Configuration field | Sets iyz to "-0.000005". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | izz="0.000126" /&gt; | Configuration field | Sets izz to "0.000126" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 96 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 97 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 98 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 101 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 102 | filename="meshes/Head_1.STL" /&gt; | Configuration field | Sets filename to "meshes/Head_1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 104 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 105 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 107 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 109 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 110 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 111 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 112 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 115 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 116 | filename="meshes/Head_1.STL" /&gt; | Configuration field | Sets filename to "meshes/Head_1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 118 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 119 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 120 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 121 | name="aahead_yaw_joint" | Configuration field | Sets name to "aahead_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 124 | xyz="0.0056 0 0.2149" | Configuration field | Sets xyz to "0.0056 0 0.2149". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 127 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 129 | link="aahead_yaw_link" /&gt; | Configuration field | Sets link to "aahead_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 131 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 133 | lower="-1.012" | Configuration field | Sets lower to "-1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | upper="1.012" | Configuration field | Sets upper to "1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | effort="6.0" | Configuration field | Sets effort to "6.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | velocity="7.85" | Configuration field | Sets velocity to "7.85". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 139 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 140 | name="aahead_pitch_link"&gt; | Configuration field | Sets name to "aahead_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 142 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 143 | xyz="0.011042 -0.00092871 0.080698" | Configuration field | Sets xyz to "0.011042 -0.00092871 0.080698". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 146 | value="0.70" /&gt; | Configuration field | Sets value to "0.70" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 148 | ixx="0.005927" | Configuration field | Sets ixx to "0.005927". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | ixy="-0.000012" | Configuration field | Sets ixy to "-0.000012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | ixz="0.000664" | Configuration field | Sets ixz to "0.000664". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | iyy="0.005776" | Configuration field | Sets iyy to "0.005776". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | iyz="-0.000033" | Configuration field | Sets iyz to "-0.000033". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | izz="0.001807" /&gt; | Configuration field | Sets izz to "0.001807" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 155 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 156 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 157 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 160 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 161 | filename="meshes/Head_2.STL" /&gt; | Configuration field | Sets filename to "meshes/Head_2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 163 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 164 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 166 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 168 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 169 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 170 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 171 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 174 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 175 | filename="meshes/Head_2.STL" /&gt; | Configuration field | Sets filename to "meshes/Head_2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 177 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 178 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 179 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 180 | name="aahead_pitch_joint" | Configuration field | Sets name to "aahead_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 183 | xyz="0 0 0.033" | Configuration field | Sets xyz to "0 0 0.033". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 186 | link="aahead_yaw_link" /&gt; | Configuration field | Sets link to "aahead_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 188 | link="aahead_pitch_link" /&gt; | Configuration field | Sets link to "aahead_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 190 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 192 | lower="-0.314" | Configuration field | Sets lower to "-0.314". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | upper="0.794" | Configuration field | Sets upper to "0.794". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | effort="6.0" | Configuration field | Sets effort to "6.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | velocity="7.85" | Configuration field | Sets velocity to "7.85". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 198 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 199 | name="aaleft_shoulder_pitch_link"&gt; | Configuration field | Sets name to "aaleft_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 201 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 202 | xyz="-0.002701 0.062383 -0.011965" | Configuration field | Sets xyz to "-0.002701 0.062383 -0.011965". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 205 | value="0.50" /&gt; | Configuration field | Sets value to "0.50" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 207 | ixx="0.002194" | Configuration field | Sets ixx to "0.002194". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | ixy="-0.000084" | Configuration field | Sets ixy to "-0.000084". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | iyy="0.000331" | Configuration field | Sets iyy to "0.000331". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | iyz="-0.000372" | Configuration field | Sets iyz to "-0.000372". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | izz="0.002139" /&gt; | Configuration field | Sets izz to "0.002139" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 214 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 215 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 216 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 219 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 220 | filename="meshes/Left_Arm_1.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 222 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 223 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 225 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 227 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 228 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 229 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 230 | name="aaleft_shoulder_pitch_joint" | Configuration field | Sets name to "aaleft_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 233 | xyz="0 0.077 0.1845" | Configuration field | Sets xyz to "0 0.077 0.1845". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 236 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 238 | link="aaleft_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "aaleft_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 240 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 242 | lower="-2.932" | Configuration field | Sets lower to "-2.932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | upper="1.196" | Configuration field | Sets upper to "1.196". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 248 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 249 | name="left_shoulder_roll_link"&gt; | Configuration field | Sets name to "left_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 251 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 252 | xyz="0.01729 0.018221 -4.329E-05" | Configuration field | Sets xyz to "0.01729 0.018221 -4.329E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 255 | value="0.09" /&gt; | Configuration field | Sets value to "0.09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 257 | ixx="0.000092" | Configuration field | Sets ixx to "0.000092". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | ixy="0.000009" | Configuration field | Sets ixy to "0.000009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | iyy="0.000068" | Configuration field | Sets iyy to "0.000068". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | izz="0.000113" /&gt; | Configuration field | Sets izz to "0.000113" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 264 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 265 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 266 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 269 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 270 | filename="meshes/Left_Arm_2.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 272 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 273 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 275 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 277 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 278 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 279 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 280 | xyz="-0.007 0 0" | Configuration field | Sets xyz to "-0.007 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 283 | &lt;cylinder radius="0.035" length="0.068" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 284 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 285 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 286 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 287 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 288 | name="left_shoulder_roll_joint" | Configuration field | Sets name to "left_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 291 | xyz="0.0025 0.068 -0.0135" | Configuration field | Sets xyz to "0.0025 0.068 -0.0135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 294 | link="aaleft_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "aaleft_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 296 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 298 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 300 | lower="-1.642" | Configuration field | Sets lower to "-1.642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | upper="1.629" | Configuration field | Sets upper to "1.629". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 306 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 307 | name="left_elbow_pitch_link"&gt; | Configuration field | Sets name to "left_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 309 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 310 | xyz="-0.0003979 0.072617 -0.00066218" | Configuration field | Sets xyz to "-0.0003979 0.072617 -0.00066218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 313 | value="0.80" /&gt; | Configuration field | Sets value to "0.80" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 315 | ixx="0.006069" | Configuration field | Sets ixx to "0.006069". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | ixy="-0.000017" | Configuration field | Sets ixy to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | iyy="0.000387" | Configuration field | Sets iyy to "0.000387". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | iyz="-0.000079" | Configuration field | Sets iyz to "-0.000079". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | izz="0.006067" /&gt; | Configuration field | Sets izz to "0.006067" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 322 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 323 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 324 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 327 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 328 | filename="meshes/Left_Arm_3.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 330 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 331 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 333 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 335 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 336 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 337 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 338 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 341 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 342 | filename="meshes/Left_Arm_3.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 344 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 345 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 346 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 347 | name="left_elbow_pitch_joint" | Configuration field | Sets name to "left_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 350 | xyz="0 0.044428 0" | Configuration field | Sets xyz to "0 0.044428 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 353 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 355 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 357 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 359 | lower="-1.885" | Configuration field | Sets lower to "-1.885". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | upper="1.885" | Configuration field | Sets upper to "1.885". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 365 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 366 | name="left_elbow_yaw_link"&gt; | Configuration field | Sets name to "left_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 368 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 369 | xyz="-0.0015751 0.084637 0.0087033" | Configuration field | Sets xyz to "-0.0015751 0.084637 0.0087033". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 372 | value="0.19" /&gt; | Configuration field | Sets value to "0.19" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 374 | ixx="0.002056" | Configuration field | Sets ixx to "0.002056". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | ixy="-0.000007" | Configuration field | Sets ixy to "-0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | ixz="-0.000002" | Configuration field | Sets ixz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | iyy="0.000082" | Configuration field | Sets iyy to "0.000082". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | iyz="0.000031" | Configuration field | Sets iyz to "0.000031". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | izz="0.002029" /&gt; | Configuration field | Sets izz to "0.002029" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 381 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 382 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 383 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 386 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 387 | filename="meshes/Left_Arm_4.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 389 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 390 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 392 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 394 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 395 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 396 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 397 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 400 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 401 | filename="meshes/Left_Arm_4.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Arm_4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 403 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 404 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 405 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 406 | name="left_elbow_yaw_joint" | Configuration field | Sets name to "left_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 409 | xyz="0 0.1215 0" | Configuration field | Sets xyz to "0 0.1215 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 412 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 414 | link="left_elbow_yaw_link" /&gt; | Configuration field | Sets link to "left_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 416 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 418 | lower="-2.242" | Configuration field | Sets lower to "-2.242". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | upper="0.816" | Configuration field | Sets upper to "0.816". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 426 | name="aaright_shoulder_pitch_link"&gt; | Configuration field | Sets name to "aaright_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 428 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 429 | xyz="-0.0026302 -0.06251 -0.01199" | Configuration field | Sets xyz to "-0.0026302 -0.06251 -0.01199". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 432 | value="0.50" /&gt; | Configuration field | Sets value to "0.50" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 434 | ixx="0.002200" | Configuration field | Sets ixx to "0.002200". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | ixy="0.000082" | Configuration field | Sets ixy to "0.000082". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | iyy="0.000332" | Configuration field | Sets iyy to "0.000332". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | iyz="0.000373" | Configuration field | Sets iyz to "0.000373". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | izz="0.002145" /&gt; | Configuration field | Sets izz to "0.002145" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 441 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 442 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 443 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 446 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 447 | filename="meshes/Right_Arm_1.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 449 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 450 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 452 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 454 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 455 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 456 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 457 | name="aaright_shoulder_pitch_joint" | Configuration field | Sets name to "aaright_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 460 | xyz="0 -0.077 0.1845" | Configuration field | Sets xyz to "0 -0.077 0.1845". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 463 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 465 | link="aaright_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "aaright_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 467 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 469 | lower="-2.932" | Configuration field | Sets lower to "-2.932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | upper="1.196" | Configuration field | Sets upper to "1.196". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 474 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 475 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 476 | name="right_shoulder_roll_link"&gt; | Configuration field | Sets name to "right_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 478 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 479 | xyz="0.017229 -0.018428 4.3784E-05" | Configuration field | Sets xyz to "0.017229 -0.018428 4.3784E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 482 | value="0.09" /&gt; | Configuration field | Sets value to "0.09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 484 | ixx="0.000092" | Configuration field | Sets ixx to "0.000092". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | ixy="-0.000009" | Configuration field | Sets ixy to "-0.000009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | iyy="0.000068" | Configuration field | Sets iyy to "0.000068". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | izz="0.000113" /&gt; | Configuration field | Sets izz to "0.000113" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 491 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 492 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 493 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 496 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 497 | filename="meshes/Right_Arm_2.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 499 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 500 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 502 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 504 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 505 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 506 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 507 | xyz="-0.007 0 0" | Configuration field | Sets xyz to "-0.007 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 510 | &lt;cylinder radius="0.035" length="0.068" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 511 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 512 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 513 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 514 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 515 | name="right_shoulder_roll_joint" | Configuration field | Sets name to "right_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 518 | xyz="0.0025 -0.068 -0.0135" | Configuration field | Sets xyz to "0.0025 -0.068 -0.0135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 521 | link="aaright_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "aaright_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 523 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 525 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 527 | lower="-1.642" | Configuration field | Sets lower to "-1.642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | upper="1.629" | Configuration field | Sets upper to "1.629". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 533 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 534 | name="right_elbow_pitch_link"&gt; | Configuration field | Sets name to "right_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 536 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 537 | xyz="-0.00039919 -0.072601 -0.00065629" | Configuration field | Sets xyz to "-0.00039919 -0.072601 -0.00065629". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 540 | value="0.80" /&gt; | Configuration field | Sets value to "0.80" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 542 | ixx="0.006070" | Configuration field | Sets ixx to "0.006070". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | ixy="0.000017" | Configuration field | Sets ixy to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | iyy="0.000388" | Configuration field | Sets iyy to "0.000388". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | iyz="0.000079" | Configuration field | Sets iyz to "0.000079". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | izz="0.006068" /&gt; | Configuration field | Sets izz to "0.006068" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 549 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 550 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 551 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 554 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 555 | filename="meshes/Right_Arm_3.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 557 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 558 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 560 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 562 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 563 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 564 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 565 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 568 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 569 | filename="meshes/Right_Arm_3.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 571 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 572 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 573 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 574 | name="right_elbow_pitch_joint" | Configuration field | Sets name to "right_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 577 | xyz="0 -0.044428 0" | Configuration field | Sets xyz to "0 -0.044428 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 580 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 582 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 584 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 586 | lower="-1.885" | Configuration field | Sets lower to "-1.885". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | upper="1.885" | Configuration field | Sets upper to "1.885". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 592 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 593 | name="right_elbow_yaw_link"&gt; | Configuration field | Sets name to "right_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 595 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 596 | xyz="-0.0015177 -0.084536 0.0086733" | Configuration field | Sets xyz to "-0.0015177 -0.084536 0.0086733". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 599 | value="0.19" /&gt; | Configuration field | Sets value to "0.19" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 601 | ixx="0.002056" | Configuration field | Sets ixx to "0.002056". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | ixy="0.000005" | Configuration field | Sets ixy to "0.000005". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | ixz="-0.000002" | Configuration field | Sets ixz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | iyy="0.000082" | Configuration field | Sets iyy to "0.000082". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | iyz="-0.000031" | Configuration field | Sets iyz to "-0.000031". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | izz="0.002030" /&gt; | Configuration field | Sets izz to "0.002030" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 608 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 609 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 610 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 613 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 614 | filename="meshes/Right_Arm_4.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 616 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 617 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 619 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 621 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 622 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 623 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 624 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 627 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 628 | filename="meshes/Right_Arm_4.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Arm_4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 630 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 631 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 632 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 633 | name="right_elbow_yaw_joint" | Configuration field | Sets name to "right_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 636 | xyz="0 -0.1215 0" | Configuration field | Sets xyz to "0 -0.1215 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 639 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 641 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 643 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 645 | lower="-0.816" | Configuration field | Sets lower to "-0.816". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | upper="2.242" | Configuration field | Sets upper to "2.242". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | effort="14.0" | Configuration field | Sets effort to "14.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | velocity="33.51" | Configuration field | Sets velocity to "33.51". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 650 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 651 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 652 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 653 | name="left_hip_pitch_link"&gt; | Configuration field | Sets name to "left_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 655 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 656 | xyz="-0.010093 -0.0019934 -0.024713" | Configuration field | Sets xyz to "-0.010093 -0.0019934 -0.024713". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 659 | value="0.69" /&gt; | Configuration field | Sets value to "0.69" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 661 | ixx="0.000781" | Configuration field | Sets ixx to "0.000781". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | ixy="0.000004" | Configuration field | Sets ixy to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | ixz="0.000167" | Configuration field | Sets ixz to "0.000167". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | iyy="0.000987" | Configuration field | Sets iyy to "0.000987". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | iyz="0.000008" | Configuration field | Sets iyz to "0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | izz="0.000604" /&gt; | Configuration field | Sets izz to "0.000604" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 668 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 669 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 670 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 673 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 674 | filename="meshes/Left_Hip_Pitch.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Hip_Pitch.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 676 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 677 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 679 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 681 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 682 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 683 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 684 | name="left_hip_pitch_joint" | Configuration field | Sets name to "left_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 687 | xyz="0 0.096 -0.077" | Configuration field | Sets xyz to "0 0.096 -0.077". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 690 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 692 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 694 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 696 | lower="-2.958" | Configuration field | Sets lower to "-2.958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | upper="2.226" | Configuration field | Sets upper to "2.226". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 699 | velocity="14.66" | Configuration field | Sets velocity to "14.66". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 701 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 702 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 703 | name="left_hip_roll_link"&gt; | Configuration field | Sets name to "left_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 704 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 705 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 706 | xyz="0.023585 0.000049 -0.024996" | Configuration field | Sets xyz to "0.023585 0.000049 -0.024996". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 709 | value="0.13" /&gt; | Configuration field | Sets value to "0.13" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 711 | ixx="0.000191" | Configuration field | Sets ixx to "0.000191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | ixz="-0.000048" | Configuration field | Sets ixz to "-0.000048". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | iyy="0.000262" | Configuration field | Sets iyy to "0.000262". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | izz="0.000150" /&gt; | Configuration field | Sets izz to "0.000150" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 718 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 719 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 720 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 723 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 724 | filename="meshes/Left_Hip_Roll.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Hip_Roll.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 726 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 727 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 729 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 731 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 732 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 733 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 734 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 737 | &lt;cylinder radius="0.036" length="0.094" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 738 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 739 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 740 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 741 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 742 | name="left_hip_roll_joint" | Configuration field | Sets name to "left_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 745 | xyz="0 0 -0.026" | Configuration field | Sets xyz to "0 0 -0.026". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 746 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 747 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 748 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 750 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 752 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 754 | lower="-0.375" | Configuration field | Sets lower to "-0.375". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | upper="1.536" | Configuration field | Sets upper to "1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | effort="43.0" | Configuration field | Sets effort to "43.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | velocity="12.57" | Configuration field | Sets velocity to "12.57". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 759 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 760 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 761 | name="left_hip_yaw_link"&gt; | Configuration field | Sets name to "left_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 763 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 764 | xyz="-0.0084744 -0.0040494 -0.087906" | Configuration field | Sets xyz to "-0.0084744 -0.0040494 -0.087906". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 767 | value="1.65" /&gt; | Configuration field | Sets value to "1.65" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 769 | ixx="0.015786" | Configuration field | Sets ixx to "0.015786". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | ixy="0.000096" | Configuration field | Sets ixy to "0.000096". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | ixz="0.001546" | Configuration field | Sets ixz to "0.001546". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | iyy="0.016140" | Configuration field | Sets iyy to "0.016140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | iyz="0.000745" | Configuration field | Sets iyz to "0.000745". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | izz="0.001551" /&gt; | Configuration field | Sets izz to "0.001551" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 776 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 777 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 778 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 781 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 782 | filename="meshes/Left_Hip_Yaw.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Hip_Yaw.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 784 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 785 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 787 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 789 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 790 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 791 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 792 | xyz="0 0 -0.03" | Configuration field | Sets xyz to "0 0 -0.03". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 795 | &lt;cylinder radius="0.04" length="0.066" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 796 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 797 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 798 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 799 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 800 | name="left_hip_yaw_joint" | Configuration field | Sets name to "left_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 803 | xyz="0.012 0 -0.0485" | Configuration field | Sets xyz to "0.012 0 -0.0485". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 805 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 806 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 808 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 810 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 812 | lower="-1.012" | Configuration field | Sets lower to "-1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | upper="1.012" | Configuration field | Sets upper to "1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 817 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 818 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 819 | name="left_knee_pitch_link"&gt; | Configuration field | Sets name to "left_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 820 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 821 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 822 | xyz="-0.00081083 0.0031459 -0.10922" | Configuration field | Sets xyz to "-0.00081083 0.0031459 -0.10922". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 825 | value="1.50" /&gt; | Configuration field | Sets value to "1.50" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 827 | ixx="0.023681" | Configuration field | Sets ixx to "0.023681". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | ixy="0.000035" | Configuration field | Sets ixy to "0.000035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | ixz="0.000222" | Configuration field | Sets ixz to "0.000222". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | iyy="0.023670" | Configuration field | Sets iyy to "0.023670". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | iyz="-0.000105" | Configuration field | Sets iyz to "-0.000105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | izz="0.001240" /&gt; | Configuration field | Sets izz to "0.001240" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 834 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 835 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 836 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 839 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 840 | filename="meshes/Left_Shank.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Shank.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 842 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 843 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 845 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 847 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 848 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 849 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 850 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 853 | &lt;cylinder radius="0.045" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 854 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 855 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 856 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 857 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 858 | xyz="0 0 -0.13" | Configuration field | Sets xyz to "0 0 -0.13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 861 | &lt;box size="0.06 0.06 0.10" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 862 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 863 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 864 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 865 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 866 | name="left_knee_pitch_joint" | Configuration field | Sets name to "left_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 869 | xyz="-0.014 0 -0.117" | Configuration field | Sets xyz to "-0.014 0 -0.117". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 872 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 874 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 876 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 878 | lower="0." | Configuration field | Sets lower to "0.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | upper="2.321" | Configuration field | Sets upper to "2.321". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | effort="112.0" | Configuration field | Sets effort to "112.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | velocity="12.57" | Configuration field | Sets velocity to "12.57". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 882 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 883 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 884 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 885 | name="left_ankle_pitch_link"&gt; | Configuration field | Sets name to "left_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 887 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 888 | xyz="0.000000 0.000000 0.000000" | Configuration field | Sets xyz to "0.000000 0.000000 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 891 | value="0.039" /&gt; | Configuration field | Sets value to "0.039" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 893 | ixx="0.000002" | Configuration field | Sets ixx to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 896 | iyy="0.000004" | Configuration field | Sets iyy to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | izz="0.000004" /&gt; | Configuration field | Sets izz to "0.000004" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 900 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 901 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 902 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 903 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 905 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 906 | filename="meshes/Left_Ankle_Cross.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Ankle_Cross.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 908 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 909 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 911 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 913 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 914 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 915 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 916 | name="left_ankle_pitch_joint" | Configuration field | Sets name to "left_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 919 | xyz="0.00019706 0.0002 -0.24519" | Configuration field | Sets xyz to "0.00019706 0.0002 -0.24519". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 922 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 924 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 926 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 928 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 929 | upper="0.345" | Configuration field | Sets upper to "0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 933 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 934 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 935 | name="left_ankle_roll_link"&gt; | Configuration field | Sets name to "left_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 937 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 938 | xyz="0.011662 0.000244 -0.014364" | Configuration field | Sets xyz to "0.011662 0.000244 -0.014364". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 939 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 940 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 941 | value="0.494" /&gt; | Configuration field | Sets value to "0.494" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 943 | ixx="0.000261" | Configuration field | Sets ixx to "0.000261". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | ixy="0.0000003" | Configuration field | Sets ixy to "0.0000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 945 | ixz="-0.000115" | Configuration field | Sets ixz to "-0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | iyy="0.001170" | Configuration field | Sets iyy to "0.001170". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | iyz="-0.0000002" | Configuration field | Sets iyz to "-0.0000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 948 | izz="0.001213" /&gt; | Configuration field | Sets izz to "0.001213" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 950 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 951 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 952 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 955 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 956 | filename="meshes/Left_Foot.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Foot.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 957 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 958 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 959 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 960 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 961 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 963 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 964 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 965 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 966 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 968 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 969 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 970 | filename="meshes/Left_Foot.STL" /&gt; | Configuration field | Sets filename to "meshes/Left_Foot.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 972 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 973 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 974 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 975 | name="left_ankle_roll_joint" | Configuration field | Sets name to "left_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 976 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 977 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 978 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 979 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 981 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 982 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 983 | link="left_ankle_roll_link" /&gt; | Configuration field | Sets link to "left_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 984 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 985 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 986 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 987 | lower="-0.345" | Configuration field | Sets lower to "-0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 988 | upper="0.345" | Configuration field | Sets upper to "0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 989 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 991 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 992 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 993 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 994 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 995 | name="right_hip_pitch_link"&gt; | Configuration field | Sets name to "right_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 996 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 997 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 998 | xyz="-0.010065 0.0020086 -0.024739" | Configuration field | Sets xyz to "-0.010065 0.0020086 -0.024739". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 999 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1000 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1001 | value="0.69" /&gt; | Configuration field | Sets value to "0.69" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1002 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1003 | ixx="0.000782" | Configuration field | Sets ixx to "0.000782". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | ixy="-0.000004" | Configuration field | Sets ixy to "-0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1005 | ixz="0.000166" | Configuration field | Sets ixz to "0.000166". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1006 | iyy="0.000988" | Configuration field | Sets iyy to "0.000988". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1007 | iyz="-0.000009" | Configuration field | Sets iyz to "-0.000009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | izz="0.000604" /&gt; | Configuration field | Sets izz to "0.000604" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1009 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1010 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1011 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1012 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1015 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1016 | filename="meshes/Right_Hip_Pitch.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Hip_Pitch.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1017 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1018 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1019 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1020 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1021 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1023 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1024 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1025 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1026 | name="right_hip_pitch_joint" | Configuration field | Sets name to "right_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1027 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1028 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1029 | xyz="0 -0.096 -0.077" | Configuration field | Sets xyz to "0 -0.096 -0.077". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1030 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1031 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1032 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1033 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1034 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1036 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1037 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1038 | lower="-2.958" | Configuration field | Sets lower to "-2.958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | upper="2.226" | Configuration field | Sets upper to "2.226". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1041 | velocity="14.66" | Configuration field | Sets velocity to "14.66". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1043 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1044 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1045 | name="right_hip_roll_link"&gt; | Configuration field | Sets name to "right_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1046 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1047 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1048 | xyz="0.023585 0.000049 -0.024996" | Configuration field | Sets xyz to "0.023585 0.000049 -0.024996". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1050 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1051 | value="0.13" /&gt; | Configuration field | Sets value to "0.13" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1052 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1053 | ixx="0.000191" | Configuration field | Sets ixx to "0.000191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1054 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1055 | ixz="-0.000048" | Configuration field | Sets ixz to "-0.000048". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1056 | iyy="0.000262" | Configuration field | Sets iyy to "0.000262". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1057 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | izz="0.000150" /&gt; | Configuration field | Sets izz to "0.000150" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1059 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1060 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1061 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1062 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1063 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1064 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1065 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1066 | filename="meshes/Right_Hip_Roll.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Hip_Roll.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1067 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1068 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1069 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1070 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1071 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1073 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1074 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1075 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1076 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1077 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1079 | &lt;cylinder radius="0.036" length="0.094" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1080 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1081 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1082 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1083 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1084 | name="right_hip_roll_joint" | Configuration field | Sets name to "right_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1087 | xyz="0 0 -0.026" | Configuration field | Sets xyz to "0 0 -0.026". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1089 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1090 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1091 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1092 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1093 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1094 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1096 | lower="-1.536" | Configuration field | Sets lower to "-1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | upper="0.375" | Configuration field | Sets upper to "0.375". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1098 | effort="43.0" | Configuration field | Sets effort to "43.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1099 | velocity="12.57" | Configuration field | Sets velocity to "12.57". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1100 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1101 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1102 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1103 | name="right_hip_yaw_link"&gt; | Configuration field | Sets name to "right_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1104 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1105 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1106 | xyz="-0.008475 0.0040392 -0.087906" | Configuration field | Sets xyz to "-0.008475 0.0040392 -0.087906". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1107 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1108 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1109 | value="1.65" /&gt; | Configuration field | Sets value to "1.65" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1110 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1111 | ixx="0.015786" | Configuration field | Sets ixx to "0.015786". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1112 | ixy="-0.000096" | Configuration field | Sets ixy to "-0.000096". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1113 | ixz="0.001546" | Configuration field | Sets ixz to "0.001546". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1114 | iyy="0.016140" | Configuration field | Sets iyy to "0.016140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | iyz="-0.000745" | Configuration field | Sets iyz to "-0.000745". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1116 | izz="0.001551" /&gt; | Configuration field | Sets izz to "0.001551" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1117 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1118 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1119 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1120 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1121 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1123 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1124 | filename="meshes/Right_Hip_Yaw.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Hip_Yaw.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1125 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1126 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1127 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1128 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1129 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1130 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1131 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1132 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1133 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1134 | xyz="0 0 -0.03" | Configuration field | Sets xyz to "0 0 -0.03". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1136 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1137 | &lt;cylinder radius="0.04" length="0.066" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1138 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1139 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1140 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1141 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1142 | name="right_hip_yaw_joint" | Configuration field | Sets name to "right_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1144 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1145 | xyz="0.012 0 -0.0485" | Configuration field | Sets xyz to "0.012 0 -0.0485". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1146 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1147 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1148 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1150 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1151 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1152 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1154 | lower="-1.012" | Configuration field | Sets lower to "-1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1155 | upper="1.012" | Configuration field | Sets upper to "1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1157 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1158 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1159 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1160 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1161 | name="right_knee_pitch_link"&gt; | Configuration field | Sets name to "right_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1162 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1163 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1164 | xyz="-0.000805 -0.003146 -0.109215" | Configuration field | Sets xyz to "-0.000805 -0.003146 -0.109215". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1165 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1166 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1167 | value="1.50" /&gt; | Configuration field | Sets value to "1.50" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1168 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1169 | ixx="0.023681" | Configuration field | Sets ixx to "0.023681". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1170 | ixy="-0.000035" | Configuration field | Sets ixy to "-0.000035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1171 | ixz="0.000221" | Configuration field | Sets ixz to "0.000221". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1172 | iyy="0.023670" | Configuration field | Sets iyy to "0.023670". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1173 | iyz="0.000105" | Configuration field | Sets iyz to "0.000105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | izz="0.001240" /&gt; | Configuration field | Sets izz to "0.001240" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1176 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1177 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1178 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1180 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1181 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1182 | filename="meshes/Right_Shank.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Shank.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1184 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1185 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1186 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1187 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1188 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1189 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1190 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1191 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1192 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1193 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1194 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1195 | &lt;cylinder radius="0.045" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1196 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1197 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1198 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1199 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1200 | xyz="0 0 -0.13" | Configuration field | Sets xyz to "0 0 -0.13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1201 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1202 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1203 | &lt;box size="0.06 0.06 0.1" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1204 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1205 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1206 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1207 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1208 | name="right_knee_pitch_joint" | Configuration field | Sets name to "right_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1209 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1210 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1211 | xyz="-0.014 0 -0.117" | Configuration field | Sets xyz to "-0.014 0 -0.117". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1212 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1214 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1216 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1217 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1218 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1219 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1220 | lower="0." | Configuration field | Sets lower to "0.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1221 | upper="2.321" | Configuration field | Sets upper to "2.321". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1222 | effort="112.0" | Configuration field | Sets effort to "112.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1223 | velocity="12.57" | Configuration field | Sets velocity to "12.57". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1224 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1225 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1226 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1227 | name="right_ankle_pitch_link"&gt; | Configuration field | Sets name to "right_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1228 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1229 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1230 | xyz="0.000000 0.000000 0.000000" | Configuration field | Sets xyz to "0.000000 0.000000 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1231 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1232 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1233 | value="0.039" /&gt; | Configuration field | Sets value to "0.039" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1235 | ixx="0.000002" | Configuration field | Sets ixx to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1236 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1237 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | iyy="0.000004" | Configuration field | Sets iyy to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1239 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | izz="0.000004" /&gt; | Configuration field | Sets izz to "0.000004" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1241 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1242 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1243 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1244 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1245 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1246 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1247 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1248 | filename="meshes/Right_Ankle_Cross.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Ankle_Cross.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1250 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1251 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1252 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1253 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1255 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1256 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1257 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1258 | name="right_ankle_pitch_joint" | Configuration field | Sets name to "right_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1259 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1260 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1261 | xyz="0.00019706 -0.0002 -0.24519" | Configuration field | Sets xyz to "0.00019706 -0.0002 -0.24519". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1262 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1263 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1264 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1265 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1266 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1268 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1269 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1270 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1271 | upper="0.345" | Configuration field | Sets upper to "0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1273 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1274 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1275 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1276 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1277 | name="right_ankle_roll_link"&gt; | Configuration field | Sets name to "right_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1279 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1280 | xyz="0.011662 -0.000244 -0.014364" | Configuration field | Sets xyz to "0.011662 -0.000244 -0.014364". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1282 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1283 | value="0.494" /&gt; | Configuration field | Sets value to "0.494" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1284 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1285 | ixx="0.000261" | Configuration field | Sets ixx to "0.000261". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1286 | ixy="-0.0000003" | Configuration field | Sets ixy to "-0.0000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1287 | ixz="-0.000115" | Configuration field | Sets ixz to "-0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1288 | iyy="0.001170" | Configuration field | Sets iyy to "0.001170". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | iyz="0.0000002" | Configuration field | Sets iyz to "0.0000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1290 | izz="0.001213" /&gt; | Configuration field | Sets izz to "0.001213" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1291 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1292 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1293 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1294 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1295 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1296 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1297 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1298 | filename="meshes/Right_Foot.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Foot.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1299 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1300 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1301 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1302 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1303 | rgba="0.75294 0.75294 0.75294 1" /&gt; | Configuration field | Sets rgba to "0.75294 0.75294 0.75294 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1305 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1306 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1307 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1308 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1309 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1310 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1311 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1312 | filename="meshes/Right_Foot.STL" /&gt; | Configuration field | Sets filename to "meshes/Right_Foot.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1313 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1314 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1315 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1316 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1317 | name="right_ankle_roll_joint" | Configuration field | Sets name to "right_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1318 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1320 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1322 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1323 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1325 | link="right_ankle_roll_link" /&gt; | Configuration field | Sets link to "right_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1326 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1327 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1328 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1329 | lower="-0.345" | Configuration field | Sets lower to "-0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1330 | upper="0.345" | Configuration field | Sets upper to "0.345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1331 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1332 | velocity="17.59" | Configuration field | Sets velocity to "17.59". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1333 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1334 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1336 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-f2ef6dfd880a95"></a>

#### 10.211 Booster_T2/assets/booster_assets/robots/T1/T1_23dof.urdf

- Package and format — · xml · mode depends on caller. 1357 lines.
- Role T1 23dof — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0" encoding="utf-8"?>
    2  <!-- This URDF was automatically created by SolidWorks to URDF Exporter! Originally created by Stephen Brawner (brawner@gmail.com) 
    3       Commit Version: 1.6.0-4-g7f85cfe  Build Version: 1.6.7995.38578
    4       For more information, please see http://wiki.ros.org/sw_urdf_exporter -->
    5  <robot
    6    name="T1">
    7    <!-- <mujoco>
    8      <compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/>
    9    </mujoco> -->
   10    <!-- for convert to mujoco
   11    <link name="world"/>
   12    <joint name="world_joint" type="floating">
   13      <origin xyz="0 0 0"/>
   14      <parent link="world"/>
   15      <child link="trunk"/>
   16    </joint>
   17    -->
   18    <link
   19      name="trunk">
   20      <inertial>
   21        <origin
   22          xyz="0.0551365401093076 -1.42058017623659E-06 0.105062332707657"
   23          rpy="0 0 0" />
   24        <mass
   25          value="11.7" />
   26        <inertia
   27          ixx="0.0915287235057927"
   28          ixy="-4.25369739206781E-07"
   29          ixz="0.000646360369011163"
   30          iyy="0.076778716903413"
   31          iyz="5.82340020271393E-07"
   32          izz="0.0556171053368987" />
   33      </inertial>
   34      <visual>
   35        <origin
   36          xyz="0 0 0"
   37          rpy="0 0 0" />
   38        <geometry>
   39          <mesh
   40            filename="meshes/Trunk.STL" />
   41        </geometry>
   42        <material
   43          name="">
   44          <color
   45            rgba="0.76 0.76 0.76 0.2" />
   46        </material>
   47      </visual>
   48      <visual>
   49        <origin
   50          xyz="0 0 0"
   51          rpy="0 0 0" />
   52        <geometry>
   53          <mesh
   54            filename="meshes/Logo.STL" />
   55        </geometry>
   56        <material
   57          name="">
   58          <color
   59            rgba="0.69804 0.69804 0.69804 1" />
   60        </material>
   61      </visual>        
   62      <collision>
   63        <origin
   64          xyz="0.06 0 0.12"
   65          rpy="0 0 0" />
   66        <geometry>
   67          <box size="0.17 0.18 0.29" />
   68        </geometry>
   69      </collision>
   70    </link>
   71    <link
   72      name="aahead_yaw_link">
   73      <inertial>
   74        <origin
   75          xyz="-0.000508 -0.001403 0.057432"
   76          rpy="0 0 0" />
   77        <mass
   78          value="0.443910" />
   79        <inertia
   80          ixx="0.000224"
   81          ixy="0.000003"
   82          ixz="0.000001"
   83          iyy="0.000241"
   84          iyz="-0.000002"
   85          izz="0.000150" />
   86      </inertial>
   87      <visual>
   88        <origin
   89          xyz="0 0 0"
   90          rpy="0 0 0" />
   91        <geometry>
   92          <mesh
   93            filename="meshes/H1.STL" />
   94        </geometry>
   95        <material
   96          name="">
   97          <color
   98            rgba="0.4 0.4 0.4 0.3" />
   99        </material>
  100      </visual>
  101      <collision>
  102        <origin
  103          xyz="0 0 0.06"
  104          rpy="1.5708 0 0" />
  105        <geometry>
  106          <cylinder radius="0.025" length="0.07" />
  107        </geometry>
  108      </collision>
  109    </link>
  110    <joint
  111      name="aahead_yaw_joint"
  112      type="revolute">
  113      <origin
  114        xyz="0.0625 0 0.243"
  115        rpy="0 0 0" />
  116      <parent
  117        link="trunk" />
  118      <child
  119        link="aahead_yaw_link" />
  120      <axis
  121        xyz="0 0 1" />
  122      <limit
  123        lower="-1.309"
  124        upper="1.309"
  125        effort="7.0"
  126        velocity="41.89" />
  127    </joint>
  128    <link
  129      name="aahead_pitch_link">
  130      <inertial>
  131        <origin
  132          xyz="0.007802 0.001262 0.098631"
  133          rpy="0 0 0" />
  134        <mass
  135          value="0.631019" />
  136        <inertia
  137          ixx="0.002025"
  138          ixy="-0.000025"
  139          ixz="0.000046"
  140          iyy="0.001920"
  141          iyz="0.000036"
  142          izz="0.001739" />
  143      </inertial>
  144      <visual>
  145        <origin
  146          xyz="0 0 0"
  147          rpy="0 0 0" />
  148        <geometry>
  149          <mesh
  150            filename="meshes/H2.STL" />
  151        </geometry>
  152        <material
  153          name="">
  154          <color
  155            rgba="0.4 0.4 0.4 0.3" />
  156        </material>
  157      </visual>
  158      <collision>
  159        <origin
  160          xyz="0.01 0 0.11"
  161          rpy="0 0 0" />
  162        <geometry>
  163          <sphere radius="0.08" />
  164        </geometry>
  165      </collision>
  166    </link>
  167    <joint
  168      name="aahead_pitch_joint"
  169      type="revolute">
  170      <origin
  171        xyz="0 0 0.06185"
  172        rpy="0 0 0" />
  173      <parent
  174        link="aahead_yaw_link" />
  175      <child
  176        link="aahead_pitch_link" />
  177      <axis
  178        xyz="0 1 0" />
  179      <limit
  180        lower="-0.35"
  181        upper="0.96"
  182        effort="7.0"
  183        velocity="41.89" />
  184    </joint>
  185    <link
  186      name="left_shoulder_pitch_link">
  187      <inertial>
  188        <origin
  189          xyz="-0.000677 0.044974 0.000000"
  190          rpy="0 0 0" />
  191        <mass
  192          value="0.53" />
  193        <inertia
  194          ixx="0.001293"
  195          ixy="-0.000017"
  196          ixz="0.000000"
  197          iyy="0.000293"
  198          iyz="0.000000"
  199          izz="0.001367" />
  200      </inertial>
  201      <visual>
  202        <origin
  203          xyz="0 0 0"
  204          rpy="0 0 0" />
  205        <geometry>
  206          <mesh
  207            filename="meshes/AL1.STL" />
  208        </geometry>
  209        <material
  210          name="">
  211          <color
  212            rgba="0.76 0.76 0.76 0.2" />
  213        </material>
  214      </visual>
  215      <collision>
  216        <origin
  217          xyz="0 0.047 0"
  218          rpy="0 1.5708 0" />
  219        <geometry>
  220          <cylinder radius="0.03" length="0.07" />
  221        </geometry>
  222      </collision>
  223    </link>
  224    <joint
  225      name="left_shoulder_pitch_joint"
  226      type="revolute">
  227      <origin
  228        xyz="0.0575 0.1063 0.219"
  229        rpy="0 0.00088113 0" />
  230      <parent
  231        link="trunk" />
  232      <child
  233        link="left_shoulder_pitch_link" />
  234      <axis
  235        xyz="0 1 0" />
  236      <limit
  237        lower="-3.276"
  238        upper="1.196"
  239        effort="38.3"
  240        velocity="17.59" />
  241    </joint>
  242    <link
  243      name="left_shoulder_roll_link">
  244      <inertial>
  245        <origin
  246          xyz="0.003862 0.037976 0.000000"
  247          rpy="0 0 0" />
  248        <mass
  249          value="0.160" />
  250        <inertia
  251          ixx="0.000345"
  252          ixy="0.000008"
  253          ixz="0.000000"
  254          iyy="0.000177"
  255          iyz="0.000000"
  256          izz="0.000401" />
  257      </inertial>
  258      <visual>
  259        <origin
  260          xyz="0 0 0"
  261          rpy="0 0 0" />
  262        <geometry>
  263          <mesh
  264            filename="meshes/AL2.STL" />
  265        </geometry>
  266        <material
  267          name="">
  268          <color
  269            rgba="0.4 0.4 0.4 0.3" />
  270        </material>
  271      </visual>
  272    </link>
  273    <joint
  274      name="left_shoulder_roll_joint"
  275      type="revolute">
  276      <origin
  277        xyz="0 0.047 0"
  278        rpy="0 0 0" />
  279      <parent
  280        link="left_shoulder_pitch_link" />
  281      <child
  282        link="left_shoulder_roll_link" />
  283      <axis
  284        xyz="1 0 0" />
  285      <limit
  286        lower="-1.623"
  287        upper="1.736"
  288        effort="38.3"
  289        velocity="17.59" />
  290    </joint>
  291    <link
  292      name="left_elbow_pitch_link">
  293      <inertial>
  294        <origin
  295          xyz="0.000000 0.085353 -0.000099"
  296          rpy="0 0 0" />
  297        <mass
  298          value="1.02" />
  299        <inertia
  300          ixx="0.012869"
  301          ixy="0.000000"
  302          ixz="0.000000"
  303          iyy="0.000621"
  304          iyz="-0.000024"
  305          izz="0.012798" />
  306      </inertial>
  307      <visual>
  308        <origin
  309          xyz="0 0 0"
  310          rpy="0 0 0" />
  311        <geometry>
  312          <mesh
  313            filename="meshes/AL3.STL" />
  314        </geometry>
  315        <material
  316          name="">
  317          <color
  318            rgba="0.4 0.4 0.4 0.3" />
  319        </material>
  320      </visual>
  321      <collision>
  322        <origin
  323          xyz="0 0.07 0"
  324          rpy="1.5708 0 0" />
  325        <geometry>
  326          <cylinder radius="0.03" length="0.19" />
  327        </geometry>
  328      </collision>
  329    </link>
  330    <joint
  331      name="left_elbow_pitch_joint"
  332      type="revolute">
  333      <origin
  334        xyz="0.00025 0.0605 0"
  335        rpy="0 0 0" />
  336      <parent
  337        link="left_shoulder_roll_link" />
  338      <child
  339        link="left_elbow_pitch_link" />
  340      <axis
  341        xyz="0 1 0" />
  342      <limit
  343        lower="-2.235"
  344        upper="2.235"
  345        effort="38.3"
  346        velocity="17.59" />
  347    </joint>
  348    <link
  349      name="left_elbow_yaw_link">
  350      <inertial>
  351        <origin
  352          xyz="-0.000107 0.11022 0.000587"
  353          rpy="0 0 0" />
  354        <mass
  355          value="0.329214" />
  356        <inertia
  357          ixx="0.008159"
  358          ixy="-0.000003"
  359          ixz="0.000000"
  360          iyy="0.000215"
  361          iyz="0.000017"
  362          izz="0.008131" />
  363      </inertial>
  364      <visual>
  365        <origin
  366          xyz="0 0 0"
  367          rpy="0 0 0" />
  368        <geometry>
  369          <mesh
  370            filename="meshes/left_hand_link.STL" />
  371        </geometry>
  372        <material
  373          name="">
  374          <color
  375            rgba="0.4 0.4 0.4 0.3" />
  376        </material>
  377      </visual>
  378      <collision>
  379        <origin
  380          xyz="0 0.12 0"
  381          rpy="1.5708 0 0" />
  382        <geometry>
  383          <cylinder radius="0.029" length="0.13" />
  384        </geometry>
  385      </collision>
  386    </link>
  387    <joint
  388      name="left_elbow_yaw_joint"
  389      type="revolute">
  390      <origin
  391        xyz="0 0.1471 0"
  392        rpy="0 0 0" />
  393      <parent
  394        link="left_elbow_pitch_link" />
  395      <child
  396        link="left_elbow_yaw_link" />
  397      <axis
  398        xyz="0 0 1" />
  399      <limit
  400        lower="-2.077"
  401        upper="1.658"
  402        effort="38.3"
  403        velocity="17.59" />
  404    </joint>
  405    <link
  406      name="right_shoulder_pitch_link">
  407      <inertial>
  408        <origin
  409          xyz="-0.000677 -0.044974 0.000000"
  410          rpy="0 0 0" />
  411        <mass
  412          value="0.53" />
  413        <inertia
  414          ixx="0.001293"
  415          ixy="-0.000017"
  416          ixz="0.000000"
  417          iyy="0.000293"
  418          iyz="0.000000"
  419          izz="0.001367" />
  420      </inertial>
  421      <visual>
  422        <origin
  423          xyz="0 0 0"
  424          rpy="0 0 0" />
  425        <geometry>
  426          <mesh
  427            filename="meshes/AR1.STL" />
  428        </geometry>
  429        <material
  430          name="">
  431          <color
  432            rgba="0.76 0.76 0.76 0.2" />
  433        </material>
  434      </visual>
  435      <collision>
  436        <origin
  437          xyz="0 -0.047 0"
  438          rpy="0 1.5708 0" />
  439        <geometry>
  440          <cylinder radius="0.03" length="0.07" />
  441        </geometry>
  442      </collision>
  443    </link>
  444    <joint
  445      name="right_shoulder_pitch_joint"
  446      type="revolute">
  447      <origin
  448        xyz="0.0575 -0.1063 0.219"
  449        rpy="0 0.00088113 0" />
  450      <parent
  451        link="trunk" />
  452      <child
  453        link="right_shoulder_pitch_link" />
  454      <axis
  455        xyz="0 1 0" />
  456      <limit
  457        lower="-3.276"
  458        upper="1.196"
  459        effort="38.3"
  460        velocity="17.59" />
  461    </joint>
  462    <link
  463      name="right_shoulder_roll_link">
  464      <inertial>
  465        <origin
  466          xyz="0.003862 -0.037976 0.000000"
  467          rpy="0 0 0" />
  468        <mass
  469          value="0.160" />
  470        <inertia
  471          ixx="0.000345"
  472          ixy="-0.000008"
  473          ixz="0.000000"
  474          iyy="0.000177"
  475          iyz="0.000000"
  476          izz="0.000401" />
  477      </inertial>
  478      <visual>
  479        <origin
  480          xyz="0 0 0"
  481          rpy="0 0 0" />
  482        <geometry>
  483          <mesh
  484            filename="meshes/AR2.STL" />
  485        </geometry>
  486        <material
  487          name="">
  488          <color
  489            rgba="0.4 0.4 0.4 0.3" />
  490        </material>
  491      </visual>
  492    </link>
  493    <joint
  494      name="right_shoulder_roll_joint"
  495      type="revolute">
  496      <origin
  497        xyz="0 -0.047 0"
  498        rpy="0 0 0" />
  499      <parent
  500        link="right_shoulder_pitch_link" />
  501      <child
  502        link="right_shoulder_roll_link" />
  503      <axis
  504        xyz="1 0 0" />
  505      <limit
  506        lower="-1.736"
  507        upper="1.623"
  508        effort="38.3"
  509        velocity="17.59" />
  510    </joint>
  511    <link
  512      name="right_elbow_pitch_link">
  513      <inertial>
  514        <origin  
  515          xyz="0.000000 -0.085353 -0.000099"
  516          rpy="0 0 0" />
  517        <mass
  518          value="1.02" />
  519        <inertia
  520          ixx="0.012869"
  521          ixy="0.000000"
  522          ixz="0.000000"
  523          iyy="0.000621"
  524          iyz="0.000024"
  525          izz="0.012798" />
  526      </inertial>
  527      <visual>
  528        <origin
  529          xyz="0 0 0"
  530          rpy="0 0 0" />
  531        <geometry>
  532          <mesh
  533            filename="meshes/AR3.STL" />
  534        </geometry>
  535        <material
  536          name="">
  537          <color
  538            rgba="0.4 0.4 0.4 0.3" />
  539        </material>
  540      </visual>
  541      <collision>
  542        <origin
  543          xyz="0 -0.07 0"
  544          rpy="1.5708 0 0" />
  545        <geometry>
  546          <cylinder radius="0.03" length="0.19" />
  547        </geometry>
  548      </collision>
  549    </link>
  550    <joint
  551      name="right_elbow_pitch_joint"
  552      type="revolute">
  553      <origin
  554        xyz="0.00025 -0.0605 0"
  555        rpy="0 0 0" />
  556      <parent
  557        link="right_shoulder_roll_link" />
  558      <child
  559        link="right_elbow_pitch_link" />
  560      <axis
  561        xyz="0 1 0" />
  562      <limit
  563        lower="-2.235"
  564        upper="2.235"
  565        effort="38.3"
  566        velocity="17.59" />
  567    </joint>
  568    <link
  569      name="right_elbow_yaw_link">
  570      <inertial>
  571        <origin
  572          xyz="-0.000107 0.11022 0.000587"
  573          rpy="0 0 0" />
  574        <mass
  575          value="0.329214" />
  576        <inertia
  577          ixx="0.008159"
  578          ixy="0.000003"
  579          ixz="0.000000"
  580          iyy="0.000215"
  581          iyz="-0.000017"
  582          izz="0.008131" />
  583      </inertial>
  584      <visual>
  585        <origin
  586          xyz="0 0 0"
  587          rpy="0 0 0" />
  588        <geometry>
  589          <mesh
  590            filename="meshes/right_hand_link.STL" />
  591        </geometry>
  592        <material
  593          name="">
  594          <color
  595            rgba="0.4 0.4 0.4 0.3" />
  596        </material>
  597      </visual>
  598      <collision>
  599        <origin
  600          xyz="0 -0.12 0"
  601          rpy="1.5708 0 0" />
  602        <geometry>
  603          <cylinder radius="0.029" length="0.13" />
  604        </geometry>
  605      </collision>
  606    </link>
  607    <joint
  608      name="right_elbow_yaw_joint"
  609      type="revolute">
  610      <origin
  611        xyz="0 -0.1471 0"
  612        rpy="0 0 0" />
  613      <parent
  614        link="right_elbow_pitch_link" />
  615      <child
  616        link="right_elbow_yaw_link" />
  617      <axis
  618        xyz="0 0 1" />
  619      <limit
  620        lower="-1.658"
  621        upper="2.077"
  622        effort="38.3"
  623        velocity="17.59" />
  624    </joint>
  625    <link
  626      name="waist_yaw_link">
  627      <inertial>
  628        <origin
  629          xyz="0.002284 0.000003 0.007301"
  630          rpy="0 0 0" />
  631        <mass
  632          value="2.581" />
  633        <inertia
  634          ixx="0.005289"
  635          ixy="0.000000"
  636          ixz="0.000207"
  637          iyy="0.005299"
  638          iyz="0.000001"
  639          izz="0.004821" />
  640      </inertial>
  641      <visual>
  642        <origin
  643          xyz="0 0 0"
  644          rpy="0 0 0" />
  645        <geometry>
  646          <mesh
  647            filename="meshes/Waist.STL" />
  648        </geometry>
  649        <material
  650          name="">
  651          <color
  652            rgba="0.4 0.4 0.4 0.3" />
  653        </material>
  654      </visual>
  655      <collision>
  656        <origin
  657          xyz="0 0 0"
  658          rpy="1.5708 0 0" />
  659        <geometry>
  660          <cylinder radius="0.06" length="0.1" />
  661        </geometry>
  662      </collision>
  663    </link>
  664    <joint
  665      name="waist_yaw_joint"
  666      type="revolute">
  667      <origin
  668        xyz="0.0625 0 -0.1155"
  669        rpy="0 0 0" />
  670      <parent
  671        link="trunk" />
  672      <child
  673        link="waist_yaw_link" />
  674      <axis
  675        xyz="0 0 1" />
  676      <limit
  677        lower="-1.012"
  678        upper="1.012"
  679        effort="68.0"
  680        velocity="14.66" />
  681    </joint>
  682    <link
  683      name="left_hip_pitch_link">
  684      <inertial>
  685        <origin
  686          xyz="0.000534 -0.007296 -0.018083"
  687          rpy="0 0 0" />
  688        <mass
  689          value="1.021" />
  690        <inertia
  691          ixx="0.001805"
  692          ixy="0.000006"
  693          ixz="-0.000015"
  694          iyy="0.001421"
  695          iyz="0.000080"
  696          izz="0.001292" />
  697      </inertial>
  698      <visual>
  699        <origin
  700          xyz="0 0 0"
  701          rpy="0 0 0" />
  702        <geometry>
  703          <mesh
  704            filename="meshes/Hip_Pitch_Left.STL" />
  705        </geometry>
  706        <material
  707          name="">
  708          <color
  709            rgba="0.76 0.76 0.76 0.2" />
  710        </material>
  711      </visual>
  712      <collision>
  713        <origin
  714          xyz="-0.002 0 -0.02"
  715          rpy="0 1.5708 0" />
  716        <geometry>
  717          <cylinder radius="0.045" length="0.085" />
  718        </geometry>
  719      </collision>
  720    </link>
  721    <joint
  722      name="left_hip_pitch_joint"
  723      type="revolute">
  724      <origin
  725        xyz="0 0.106 0"
  726        rpy="0 0 0" />
  727      <parent
  728        link="waist_yaw_link" />
  729      <child
  730        link="left_hip_pitch_link" />
  731      <axis
  732        xyz="0 1 0" />
  733      <limit
  734        lower="-2.967"
  735        upper="2.191"
  736        effort="98.8"
  737        velocity="15.29" />
  738    </joint>
  739    <link
  740      name="left_hip_roll_link">
  741      <inertial>
  742        <origin
  743          xyz="0.001101 0.000024 -0.053750"
  744          rpy="0 0 0" />
  745        <mass
  746          value="0.385" />
  747        <inertia
  748          ixx="0.001517"
  749          ixy="0.000000"
  750          ixz="0.000017"
  751          iyy="0.001743"
  752          iyz="0.000000"
  753          izz="0.000515" />
  754      </inertial>
  755      <visual>
  756        <origin
  757          xyz="0 0 0"
  758          rpy="0 0 0" />
  759        <geometry>
  760          <mesh
  761            filename="meshes/Hip_Roll_Left.STL" />
  762        </geometry>
  763        <material
  764          name="">
  765          <color
  766            rgba="0.4 0.4 0.4 0.3" />
  767        </material>
  768      </visual>
  769      <collision>
  770        <origin
  771          xyz="0 0 -0.11"
  772          rpy="0 0 0" />
  773        <geometry>
  774          <cylinder radius="0.045" length="0.08" />
  775        </geometry>
  776      </collision>
  777    </link>
  778    <joint
  779      name="left_hip_roll_joint"
  780      type="revolute">
  781      <origin
  782        xyz="0 0 -0.02"
  783        rpy="0 0 0" />
  784      <parent
  785        link="left_hip_pitch_link" />
  786      <child
  787        link="left_hip_roll_link" />
  788      <axis
  789        xyz="1 0 0" />
  790      <limit
  791        lower="-0.363"
  792        upper="1.536"
  793        effort="68.0"
  794        velocity="14.66" />
  795    </joint>
  796    <link
  797      name="left_hip_yaw_link">
  798      <inertial>
  799        <origin
  800          xyz="-0.007233 0.000206 -0.089184"
  801          rpy="0 0 0" />
  802        <mass
  803          value="2.166" />
  804        <inertia
  805          ixx="0.025108"
  806          ixy="-0.000007"
  807          ixz="0.002094"
  808          iyy="0.025733"
  809          iyz="-0.000050"
  810          izz="0.002787" />
  811      </inertial>
  812      <visual>
  813        <origin
  814          xyz="0 0 0"
  815          rpy="0 0 0" />
  816        <geometry>
  817          <mesh
  818            filename="meshes/Hip_Yaw_Left.STL" />
  819        </geometry>
  820        <material
  821          name="">
  822          <color
  823            rgba="0.4 0.4 0.4 0.3" />
  824        </material>
  825      </visual>
  826      <collision>
  827        <origin
  828          xyz="-0.015 0 -0.135"
  829          rpy="1.5708 0 0" />
  830        <geometry>
  831          <cylinder radius="0.055" length="0.09" />
  832        </geometry>
  833      </collision>
  834    </link>
  835    <joint
  836      name="left_hip_yaw_joint"
  837      type="revolute">
  838      <origin
  839        xyz="0 0 -0.081854"
  840        rpy="0 0 0" />
  841      <parent
  842        link="left_hip_roll_link" />
  843      <child
  844        link="left_hip_yaw_link" />
  845      <axis
  846        xyz="0 0 1" />
  847      <limit
  848        lower="-1.076"
  849        upper="1.062"
  850        effort="68.0"
  851        velocity="14.66" />
  852    </joint>
  853    <link
  854      name="left_knee_pitch_link">
  855      <inertial>
  856        <origin
  857          xyz="-0.006012 0.000259 -0.124318"
  858          rpy="0 0 0" />
  859        <mass
  860          value="1.82" />
  861        <inertia
  862          ixx="0.034618"
  863          ixy="0.000011"
  864          ixz="0.001561"
  865          iyy="0.034539"
  866          iyz="0.000197"
  867          izz="0.001934" />
  868      </inertial>
  869      <visual>
  870        <origin
  871          xyz="0 0 0"
  872          rpy="0 0 0" />
  873        <geometry>
  874          <mesh
  875            filename="meshes/Shank_Left.STL" />
  876        </geometry>
  877        <material
  878          name="">
  879          <color
  880            rgba="0.4 0.4 0.4 0.3" />
  881        </material>
  882      </visual>
  883      <collision>
  884        <origin
  885          xyz="0 0 -0.15"
  886          rpy="0 0 0" />
  887        <geometry>
  888          <box size="0.1 0.08 0.14" />
  889        </geometry>
  890      </collision>
  891    </link>
  892    <joint
  893      name="left_knee_pitch_joint"
  894      type="revolute">
  895      <origin
  896        xyz="-0.014 0 -0.134"
  897        rpy="0 0 0" />
  898      <parent
  899        link="left_hip_yaw_link" />
  900      <child
  901        link="left_knee_pitch_link" />
  902      <axis
  903        xyz="0 1 0" />
  904      <limit
  905        lower="0"
  906        upper="2.145"
  907        effort="130.5"
  908        velocity="14.76" />
  909    </joint>
  910    <link
  911      name="left_ankle_pitch_link">
  912      <inertial>
  913        <origin
  914          xyz="-0.003722 0.000000 -0.007981"
  915          rpy="0 0 0" />
  916        <mass
  917          value="0.073" />
  918        <inertia
  919          ixx="0.000012"
  920          ixy="0.000000"
  921          ixz="0.000003"
  922          iyy="0.000029"
  923          iyz="0.000000"
  924          izz="0.000025" />
  925      </inertial>
  926      <visual>
  927        <origin
  928          xyz="0 0 0"
  929          rpy="0 0 0" />
  930        <geometry>
  931          <mesh
  932            filename="meshes/Ankle_Cross_Left.STL" />
  933        </geometry>
  934        <material
  935          name="">
  936          <color
  937            rgba="0.4 0.4 0.4 0.3" />
  938        </material>
  939      </visual>
  940    </link>
  941    <joint
  942      name="left_ankle_pitch_joint"
  943      type="revolute">
  944      <origin
  945        xyz="0 0 -0.28"
  946        rpy="0 0 0" />
  947      <parent
  948        link="left_knee_pitch_link" />
  949      <child
  950        link="left_ankle_pitch_link" />
  951      <axis
  952        xyz="0 1 0" />
  953      <limit
  954        lower="-0.87"
  955        upper="0.35"
  956        effort="73.1"
  957        velocity="12.57" />
  958    </joint>
  959    <link
  960      name="left_ankle_roll_link">
  961      <inertial>
  962        <origin
  963          xyz="-0.000249 0.000000 -0.009140"
  964          rpy="0 0 0" />
  965        <mass
  966          value="0.685" />
  967        <inertia
  968          ixx="0.001738"
  969          ixy="0.000000"
  970          ixz="-0.000147"
  971          iyy="0.002385"
  972          iyz="0.000000"
  973          izz="0.002671" />
  974      </inertial>
  975      <visual>
  976        <origin
  977          xyz="0 0 0"
  978          rpy="0 0 0" />
  979        <geometry>
  980          <mesh
  981            filename="meshes/left_foot_link.STL" />
  982        </geometry>
  983        <material
  984          name="">
  985          <color
  986            rgba="0.4 0.4 0.4 0.3" />
  987        </material>
  988      </visual>
  989      <collision>
  990        <origin
  991          xyz="0.0101079 0 -0.0214208"
  992          rpy="0 0 0" />
  993        <geometry>
  994          <box size="0.224868 0.1 0.04366" />
  995        </geometry>
  996      </collision>
  997    </link>
  998    <joint
  999      name="left_ankle_roll_joint"
 1000      type="revolute">
 1001      <origin
 1002        xyz="0 0.00025 -0.012"
 1003        rpy="0 0 0" />
 1004      <parent
 1005        link="left_ankle_pitch_link" />
 1006      <child
 1007        link="left_ankle_roll_link" />
 1008      <axis
 1009        xyz="1 0 0" />
 1010      <limit
 1011        lower="-0.44"
 1012        upper="0.44"
 1013        effort="17.2"
 1014        velocity="12.57" />
 1015    </joint>
 1016    <link
 1017      name="right_hip_pitch_link">
 1018      <inertial>
 1019        <origin
 1020          xyz="0.000534 0.007514 -0.018082"
 1021          rpy="0 0 0" />
 1022        <mass
 1023          value="1.021" />
 1024        <inertia
 1025          ixx="0.001805"
 1026          ixy="-0.000008"
 1027          ixz="-0.000015"
 1028          iyy="0.001421"
 1029          iyz="-0.000085"
 1030          izz="0.001292" />
 1031      </inertial>
 1032      <visual>
 1033        <origin
 1034          xyz="0 0 0"
 1035          rpy="0 0 0" />
 1036        <geometry>
 1037          <mesh
 1038            filename="meshes/Hip_Pitch_Right.STL" />
 1039        </geometry>
 1040        <material
 1041          name="">
 1042          <color
 1043            rgba="0.76 0.76 0.76 0.2" />
 1044        </material>
 1045      </visual>
 1046      <collision>
 1047        <origin
 1048          xyz="-0.002 0 -0.02"
 1049          rpy="0 1.5708 0" />
 1050        <geometry>
 1051          <cylinder radius="0.045" length="0.085" />
 1052        </geometry>
 1053      </collision>
 1054    </link>
 1055    <joint
 1056      name="right_hip_pitch_joint"
 1057      type="revolute">
 1058      <origin
 1059        xyz="0 -0.106 0"
 1060        rpy="0 0 0" />
 1061      <parent
 1062        link="waist_yaw_link" />
 1063      <child
 1064        link="right_hip_pitch_link" />
 1065      <axis
 1066        xyz="0 1 0" />
 1067      <limit
 1068        lower="-2.967"
 1069        upper="2.191"
 1070        effort="98.8"
 1071        velocity="15.29" />
 1072    </joint>
 1073    <link
 1074      name="right_hip_roll_link">
 1075      <inertial>
 1076        <origin
 1077          xyz="0.001099 0.000024 -0.053748"
 1078          rpy="0 0 0" />
 1079        <mass
 1080          value="0.385" />
 1081        <inertia
 1082          ixx="0.001517"
 1083          ixy="0.000000"
 1084          ixz="0.000017"
 1085          iyy="0.001743"
 1086          iyz="0.000000"
 1087          izz="0.000515" />
 1088      </inertial>
 1089      <visual>
 1090        <origin
 1091          xyz="0 0 0"
 1092          rpy="0 0 0" />
 1093        <geometry>
 1094          <mesh
 1095            filename="meshes/Hip_Roll_Right.STL" />
 1096        </geometry>
 1097        <material
 1098          name="">
 1099          <color
 1100            rgba="0.4 0.4 0.4 0.3" />
 1101        </material>
 1102      </visual>
 1103      <collision>
 1104        <origin
 1105          xyz="0 0 -0.11"
 1106          rpy="0 0 0" />
 1107        <geometry>
 1108          <cylinder radius="0.045" length="0.08" />
 1109        </geometry>
 1110      </collision>
 1111    </link>
 1112    <joint
 1113      name="right_hip_roll_joint"
 1114      type="revolute">
 1115      <origin
 1116        xyz="0 0 -0.02"
 1117        rpy="0 0 0" />
 1118      <parent
 1119        link="right_hip_pitch_link" />
 1120      <child
 1121        link="right_hip_roll_link" />
 1122      <axis
 1123        xyz="1 0 0" />
 1124      <limit
 1125        lower="-1.536"
 1126        upper="0.363"
 1127        effort="68.0"
 1128        velocity="14.66" />
 1129    </joint>
 1130    <link
 1131      name="right_hip_yaw_link">
 1132      <inertial>
 1133        <origin
 1134          xyz="-0.007191 -0.000149 -0.089220"
 1135          rpy="0 0 0" />
 1136        <mass
 1137          value="2.17" />
 1138        <inertia
 1139          ixx="0.025137"
 1140          ixy="0.000006"
 1141          ixz="0.002086"
 1142          iyy="0.025762"
 1143          iyz="0.000044"
 1144          izz="0.002787" />
 1145      </inertial>
 1146      <visual>
 1147        <origin
 1148          xyz="0 0 0"
 1149          rpy="0 0 0" />
 1150        <geometry>
 1151          <mesh
 1152            filename="meshes/Hip_Yaw_Right.STL" />
 1153        </geometry>
 1154        <material
 1155          name="">
 1156          <color
 1157            rgba="0.4 0.4 0.4 0.3" />
 1158        </material>
 1159      </visual>
 1160      <collision>
 1161        <origin
 1162          xyz="-0.015 0 -0.135"
 1163          rpy="1.5708 0 0" />
 1164        <geometry>
 1165          <cylinder radius="0.055" length="0.09" />
 1166        </geometry>
 1167      </collision>
 1168    </link>
 1169    <joint
 1170      name="right_hip_yaw_joint"
 1171      type="revolute">
 1172      <origin
 1173        xyz="0 0 -0.081854"
 1174        rpy="0 0 0" />
 1175      <parent
 1176        link="right_hip_roll_link" />
 1177      <child
 1178        link="right_hip_yaw_link" />
 1179      <axis
 1180        xyz="0 0 1" />
 1181      <limit
 1182        lower="-1.076"
 1183        upper="1.062"
 1184        effort="68.0"
 1185        velocity="14.66" />
 1186    </joint>
 1187    <link
 1188      name="right_knee_pitch_link">
 1189      <inertial>
 1190        <origin
 1191          xyz="-0.005741 -0.000541 -0.122602"
 1192          rpy="0 0 0" />
 1193        <mass
 1194          value="1.82" />
 1195        <inertia
 1196          ixx="0.035098"
 1197          ixy="-0.000009"
 1198          ixz="0.001554"
 1199          iyy="0.034958"
 1200          iyz="-0.000086"
 1201          izz="0.002039" />
 1202      </inertial>
 1203      <visual>
 1204        <origin
 1205          xyz="0 0 0"
 1206          rpy="0 0 0" />
 1207        <geometry>
 1208          <mesh
 1209            filename="meshes/Shank_Right.STL" />
 1210        </geometry>
 1211        <material
 1212          name="">
 1213          <color
 1214            rgba="0.4 0.4 0.4 0.3" />
 1215        </material>
 1216      </visual>
 1217      <collision>
 1218        <origin
 1219          xyz="0 0 -0.15"
 1220          rpy="0 0 0" />
 1221        <geometry>
 1222          <box size="0.1 0.08 0.14" />
 1223        </geometry>
 1224      </collision>
 1225    </link>
 1226    <joint
 1227      name="right_knee_pitch_joint"
 1228      type="revolute">
 1229      <origin
 1230        xyz="-0.014 0 -0.134"
 1231        rpy="0 0 0" />
 1232      <parent
 1233        link="right_hip_yaw_link" />
 1234      <child
 1235        link="right_knee_pitch_link" />
 1236      <axis
 1237        xyz="0 1 0" />
 1238      <limit
 1239        lower="0"
 1240        upper="2.145"
 1241        effort="130.5"
 1242        velocity="14.76" />
 1243    </joint>
 1244    <link
 1245      name="right_ankle_pitch_link">
 1246      <inertial>
 1247        <origin
 1248          xyz="-0.003722 0.000000 -0.007981"
 1249          rpy="0 0 0" />
 1250        <mass
 1251          value="0.073" />
 1252        <inertia
 1253          ixx="0.000012"
 1254          ixy="0.000000"
 1255          ixz="0.000003"
 1256          iyy="0.000029"
 1257          iyz="0.000000"
 1258          izz="0.000025" />
 1259      </inertial>
 1260      <visual>
 1261        <origin
 1262          xyz="0 0 0"
 1263          rpy="0 0 0" />
 1264        <geometry>
 1265          <mesh
 1266            filename="meshes/Ankle_Cross_Right.STL" />
 1267        </geometry>
 1268        <material
 1269          name="">
 1270          <color
 1271            rgba="0.4 0.4 0.4 0.3" />
 1272        </material>
 1273      </visual>
 1274    </link>
 1275    <joint
 1276      name="right_ankle_pitch_joint"
 1277      type="revolute">
 1278      <origin
 1279        xyz="0 0 -0.28"
 1280        rpy="0 0 0" />
 1281      <parent
 1282        link="right_knee_pitch_link" />
 1283      <child
 1284        link="right_ankle_pitch_link" />
 1285      <axis
 1286        xyz="0 1 0" />
 1287      <limit
 1288        lower="-0.87"
 1289        upper="0.35"
 1290        effort="73.1"
 1291        velocity="12.57" />
 1292    </joint>
 1293    <link
 1294      name="right_ankle_roll_link">
 1295      <inertial>
 1296        <origin
 1297          xyz="-0.000248 0.000000 -0.009140"
 1298          rpy="0 0 0" />
 1299        <mass
 1300          value="0.685" />
 1301        <inertia
 1302          ixx="0.001738"
 1303          ixy="0.000000"
 1304          ixz="-0.000147"
 1305          iyy="0.002385"
 1306          iyz="0.000000"
 1307          izz="0.002671" />
 1308      </inertial>
 1309      <visual>
 1310        <origin
 1311          xyz="0 0 0"
 1312          rpy="0 0 0" />
 1313        <geometry>
 1314          <mesh
 1315            filename="meshes/right_foot_link.STL" />
 1316        </geometry>
 1317        <material
 1318          name="">
 1319          <color
 1320            rgba="0.4 0.4 0.4 0.3" />
 1321        </material>
 1322      </visual>
 1323      <collision>
 1324        <origin
 1325          xyz="0.0101079 0 -0.0214208"
 1326          rpy="0 0 0" />
 1327        <geometry>
 1328          <box size="0.224868 0.1 0.04366" />
 1329        </geometry>
 1330      </collision>
 1331    </link>
 1332    <joint
 1333      name="right_ankle_roll_joint"
 1334      type="revolute">
 1335      <origin
 1336        xyz="0 -0.00025 -0.012"
 1337        rpy="0 0 0" />
 1338      <parent
 1339        link="right_ankle_pitch_link" />
 1340      <child
 1341        link="right_ankle_roll_link" />
 1342      <axis
 1343        xyz="1 0 0" />
 1344      <limit
 1345        lower="-0.44"
 1346        upper="0.44"
 1347        effort="17.2"
 1348        velocity="12.57" />
 1349    </joint>
 1350  
 1351    <link name="head_realsense_rgb_link" />
 1352    <joint name="head_realsense_rgb_joint" type="fixed">
 1353      <origin xyz="0.063961 -0.0115 0.108406" rpy="-1.71042267 0 -1.570796" />
 1354      <parent link="aahead_pitch_link" />
 1355      <child link="head_realsense_rgb_link" />
 1356    </joint>
 1357  </robot>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0" encoding="utf-8"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0" encoding="utf-8"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;!-- This URDF was automatically created by SolidWorks to URDF Exporter! Originally created by Stephen Brawner (brawner@gmail.com) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | Commit Version: 1.6.0-4-g7f85cfe  Build Version: 1.6.7995.38578 | Statement / continuation | Contributes Commit Version: 1.6.0-4-g7f85cfe Build Version: 1.6.7995.38578 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; | Statement / continuation | Contributes For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | &lt;robot | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 6 | name="T1"&gt; | Configuration field | Sets name to "T1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | &lt;!-- &lt;mujoco&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | &lt;compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 9 | &lt;/mujoco&gt; --&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 10 | &lt;!-- for convert to mujoco | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | &lt;link name="world"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 12 | &lt;joint name="world_joint" type="floating"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 13 | &lt;origin xyz="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 14 | &lt;parent link="world"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 15 | &lt;child link="trunk"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 16 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 17 | --&gt; | Statement / continuation | Contributes --&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 19 | name="trunk"&gt; | Configuration field | Sets name to "trunk"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 21 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 22 | xyz="0.0551365401093076 -1.42058017623659E-06 0.105062332707657" | Configuration field | Sets xyz to "0.0551365401093076 -1.42058017623659E-06 0.105062332707657". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 25 | value="11.7" /&gt; | Configuration field | Sets value to "11.7" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 27 | ixx="0.0915287235057927" | Configuration field | Sets ixx to "0.0915287235057927". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | ixy="-4.25369739206781E-07" | Configuration field | Sets ixy to "-4.25369739206781E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | ixz="0.000646360369011163" | Configuration field | Sets ixz to "0.000646360369011163". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | iyy="0.076778716903413" | Configuration field | Sets iyy to "0.076778716903413". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | iyz="5.82340020271393E-07" | Configuration field | Sets iyz to "5.82340020271393E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | izz="0.0556171053368987" /&gt; | Configuration field | Sets izz to "0.0556171053368987" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 34 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 35 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 36 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 39 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 40 | filename="meshes/Trunk.STL" /&gt; | Configuration field | Sets filename to "meshes/Trunk.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 42 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 43 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 45 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 47 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 48 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 49 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 50 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 53 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 54 | filename="meshes/Logo.STL" /&gt; | Configuration field | Sets filename to "meshes/Logo.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 56 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 57 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 59 | rgba="0.69804 0.69804 0.69804 1" /&gt; | Configuration field | Sets rgba to "0.69804 0.69804 0.69804 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 61 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 62 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 63 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 64 | xyz="0.06 0 0.12" | Configuration field | Sets xyz to "0.06 0 0.12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 67 | &lt;box size="0.17 0.18 0.29" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 68 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 69 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 70 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 71 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 72 | name="aahead_yaw_link"&gt; | Configuration field | Sets name to "aahead_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 74 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 75 | xyz="-0.000508 -0.001403 0.057432" | Configuration field | Sets xyz to "-0.000508 -0.001403 0.057432". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 78 | value="0.443910" /&gt; | Configuration field | Sets value to "0.443910" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 80 | ixx="0.000224" | Configuration field | Sets ixx to "0.000224". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | ixy="0.000003" | Configuration field | Sets ixy to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | ixz="0.000001" | Configuration field | Sets ixz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | iyy="0.000241" | Configuration field | Sets iyy to "0.000241". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | iyz="-0.000002" | Configuration field | Sets iyz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | izz="0.000150" /&gt; | Configuration field | Sets izz to "0.000150" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 87 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 88 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 89 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 92 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 93 | filename="meshes/H1.STL" /&gt; | Configuration field | Sets filename to "meshes/H1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 95 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 96 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 98 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 100 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 101 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 102 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 103 | xyz="0 0 0.06" | Configuration field | Sets xyz to "0 0 0.06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 106 | &lt;cylinder radius="0.025" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 107 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 108 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 109 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 110 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 111 | name="aahead_yaw_joint" | Configuration field | Sets name to "aahead_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 114 | xyz="0.0625 0 0.243" | Configuration field | Sets xyz to "0.0625 0 0.243". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 117 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 119 | link="aahead_yaw_link" /&gt; | Configuration field | Sets link to "aahead_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 121 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 123 | lower="-1.309" | Configuration field | Sets lower to "-1.309". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | upper="1.309" | Configuration field | Sets upper to "1.309". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | effort="7.0" | Configuration field | Sets effort to "7.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 128 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 129 | name="aahead_pitch_link"&gt; | Configuration field | Sets name to "aahead_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 131 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 132 | xyz="0.007802 0.001262 0.098631" | Configuration field | Sets xyz to "0.007802 0.001262 0.098631". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 135 | value="0.631019" /&gt; | Configuration field | Sets value to "0.631019" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 137 | ixx="0.002025" | Configuration field | Sets ixx to "0.002025". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | ixy="-0.000025" | Configuration field | Sets ixy to "-0.000025". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | ixz="0.000046" | Configuration field | Sets ixz to "0.000046". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | iyy="0.001920" | Configuration field | Sets iyy to "0.001920". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | iyz="0.000036" | Configuration field | Sets iyz to "0.000036". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | izz="0.001739" /&gt; | Configuration field | Sets izz to "0.001739" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 144 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 145 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 146 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 149 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 150 | filename="meshes/H2.STL" /&gt; | Configuration field | Sets filename to "meshes/H2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 152 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 153 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 155 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 157 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 158 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 159 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 160 | xyz="0.01 0 0.11" | Configuration field | Sets xyz to "0.01 0 0.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 163 | &lt;sphere radius="0.08" /&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 164 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 165 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 166 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 167 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 168 | name="aahead_pitch_joint" | Configuration field | Sets name to "aahead_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 171 | xyz="0 0 0.06185" | Configuration field | Sets xyz to "0 0 0.06185". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 174 | link="aahead_yaw_link" /&gt; | Configuration field | Sets link to "aahead_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 176 | link="aahead_pitch_link" /&gt; | Configuration field | Sets link to "aahead_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 178 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 180 | lower="-0.35" | Configuration field | Sets lower to "-0.35". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | upper="0.96" | Configuration field | Sets upper to "0.96". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | effort="7.0" | Configuration field | Sets effort to "7.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 185 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 186 | name="left_shoulder_pitch_link"&gt; | Configuration field | Sets name to "left_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 188 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 189 | xyz="-0.000677 0.044974 0.000000" | Configuration field | Sets xyz to "-0.000677 0.044974 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 192 | value="0.53" /&gt; | Configuration field | Sets value to "0.53" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 194 | ixx="0.001293" | Configuration field | Sets ixx to "0.001293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | ixy="-0.000017" | Configuration field | Sets ixy to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | iyy="0.000293" | Configuration field | Sets iyy to "0.000293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | izz="0.001367" /&gt; | Configuration field | Sets izz to "0.001367" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 201 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 202 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 203 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 206 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 207 | filename="meshes/AL1.STL" /&gt; | Configuration field | Sets filename to "meshes/AL1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 209 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 210 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 212 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 214 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 215 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 216 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 217 | xyz="0 0.047 0" | Configuration field | Sets xyz to "0 0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 220 | &lt;cylinder radius="0.03" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 221 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 222 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 223 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 224 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 225 | name="left_shoulder_pitch_joint" | Configuration field | Sets name to "left_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 228 | xyz="0.0575 0.1063 0.219" | Configuration field | Sets xyz to "0.0575 0.1063 0.219". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | rpy="0 0.00088113 0" /&gt; | Configuration field | Sets rpy to "0 0.00088113 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 231 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 233 | link="left_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "left_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 235 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 237 | lower="-3.276" | Configuration field | Sets lower to "-3.276". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | upper="1.196" | Configuration field | Sets upper to "1.196". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 242 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 243 | name="left_shoulder_roll_link"&gt; | Configuration field | Sets name to "left_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 245 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 246 | xyz="0.003862 0.037976 0.000000" | Configuration field | Sets xyz to "0.003862 0.037976 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 249 | value="0.160" /&gt; | Configuration field | Sets value to "0.160" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 251 | ixx="0.000345" | Configuration field | Sets ixx to "0.000345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | ixy="0.000008" | Configuration field | Sets ixy to "0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | iyy="0.000177" | Configuration field | Sets iyy to "0.000177". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | izz="0.000401" /&gt; | Configuration field | Sets izz to "0.000401" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 258 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 259 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 260 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 263 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 264 | filename="meshes/AL2.STL" /&gt; | Configuration field | Sets filename to "meshes/AL2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 266 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 267 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 269 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 271 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 272 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 273 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 274 | name="left_shoulder_roll_joint" | Configuration field | Sets name to "left_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 277 | xyz="0 0.047 0" | Configuration field | Sets xyz to "0 0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 280 | link="left_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "left_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 282 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 284 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 286 | lower="-1.623" | Configuration field | Sets lower to "-1.623". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | upper="1.736" | Configuration field | Sets upper to "1.736". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 291 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 292 | name="left_elbow_pitch_link"&gt; | Configuration field | Sets name to "left_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 294 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 295 | xyz="0.000000 0.085353 -0.000099" | Configuration field | Sets xyz to "0.000000 0.085353 -0.000099". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 298 | value="1.02" /&gt; | Configuration field | Sets value to "1.02" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 300 | ixx="0.012869" | Configuration field | Sets ixx to "0.012869". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | iyy="0.000621" | Configuration field | Sets iyy to "0.000621". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | iyz="-0.000024" | Configuration field | Sets iyz to "-0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | izz="0.012798" /&gt; | Configuration field | Sets izz to "0.012798" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 307 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 308 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 309 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 312 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 313 | filename="meshes/AL3.STL" /&gt; | Configuration field | Sets filename to "meshes/AL3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 315 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 316 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 318 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 320 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 321 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 322 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 323 | xyz="0 0.07 0" | Configuration field | Sets xyz to "0 0.07 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 326 | &lt;cylinder radius="0.03" length="0.19" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 327 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 328 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 329 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 330 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 331 | name="left_elbow_pitch_joint" | Configuration field | Sets name to "left_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 334 | xyz="0.00025 0.0605 0" | Configuration field | Sets xyz to "0.00025 0.0605 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 337 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 339 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 341 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 343 | lower="-2.235" | Configuration field | Sets lower to "-2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | upper="2.235" | Configuration field | Sets upper to "2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 348 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 349 | name="left_elbow_yaw_link"&gt; | Configuration field | Sets name to "left_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 351 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 352 | xyz="-0.000107 0.11022 0.000587" | Configuration field | Sets xyz to "-0.000107 0.11022 0.000587". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 355 | value="0.329214" /&gt; | Configuration field | Sets value to "0.329214" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 357 | ixx="0.008159" | Configuration field | Sets ixx to "0.008159". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | ixy="-0.000003" | Configuration field | Sets ixy to "-0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | iyy="0.000215" | Configuration field | Sets iyy to "0.000215". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | iyz="0.000017" | Configuration field | Sets iyz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | izz="0.008131" /&gt; | Configuration field | Sets izz to "0.008131" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 364 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 365 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 366 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 369 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 370 | filename="meshes/left_hand_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hand_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 372 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 373 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 375 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 377 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 378 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 379 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 380 | xyz="0 0.12 0" | Configuration field | Sets xyz to "0 0.12 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 383 | &lt;cylinder radius="0.029" length="0.13" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 384 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 385 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 386 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 387 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 388 | name="left_elbow_yaw_joint" | Configuration field | Sets name to "left_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 391 | xyz="0 0.1471 0" | Configuration field | Sets xyz to "0 0.1471 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 394 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 396 | link="left_elbow_yaw_link" /&gt; | Configuration field | Sets link to "left_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 398 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 400 | lower="-2.077" | Configuration field | Sets lower to "-2.077". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | upper="1.658" | Configuration field | Sets upper to "1.658". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 405 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 406 | name="right_shoulder_pitch_link"&gt; | Configuration field | Sets name to "right_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 408 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 409 | xyz="-0.000677 -0.044974 0.000000" | Configuration field | Sets xyz to "-0.000677 -0.044974 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 412 | value="0.53" /&gt; | Configuration field | Sets value to "0.53" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 414 | ixx="0.001293" | Configuration field | Sets ixx to "0.001293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | ixy="-0.000017" | Configuration field | Sets ixy to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | iyy="0.000293" | Configuration field | Sets iyy to "0.000293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | izz="0.001367" /&gt; | Configuration field | Sets izz to "0.001367" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 421 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 422 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 423 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 426 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 427 | filename="meshes/AR1.STL" /&gt; | Configuration field | Sets filename to "meshes/AR1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 429 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 430 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 432 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 434 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 435 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 436 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 437 | xyz="0 -0.047 0" | Configuration field | Sets xyz to "0 -0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 440 | &lt;cylinder radius="0.03" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 441 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 442 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 443 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 444 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 445 | name="right_shoulder_pitch_joint" | Configuration field | Sets name to "right_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 448 | xyz="0.0575 -0.1063 0.219" | Configuration field | Sets xyz to "0.0575 -0.1063 0.219". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | rpy="0 0.00088113 0" /&gt; | Configuration field | Sets rpy to "0 0.00088113 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 451 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 453 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 455 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 457 | lower="-3.276" | Configuration field | Sets lower to "-3.276". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | upper="1.196" | Configuration field | Sets upper to "1.196". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 462 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 463 | name="right_shoulder_roll_link"&gt; | Configuration field | Sets name to "right_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 465 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 466 | xyz="0.003862 -0.037976 0.000000" | Configuration field | Sets xyz to "0.003862 -0.037976 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 469 | value="0.160" /&gt; | Configuration field | Sets value to "0.160" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 471 | ixx="0.000345" | Configuration field | Sets ixx to "0.000345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | ixy="-0.000008" | Configuration field | Sets ixy to "-0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | iyy="0.000177" | Configuration field | Sets iyy to "0.000177". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | izz="0.000401" /&gt; | Configuration field | Sets izz to "0.000401" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 478 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 479 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 480 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 483 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 484 | filename="meshes/AR2.STL" /&gt; | Configuration field | Sets filename to "meshes/AR2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 486 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 487 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 489 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 491 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 492 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 493 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 494 | name="right_shoulder_roll_joint" | Configuration field | Sets name to "right_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 497 | xyz="0 -0.047 0" | Configuration field | Sets xyz to "0 -0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 500 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 502 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 504 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 506 | lower="-1.736" | Configuration field | Sets lower to "-1.736". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | upper="1.623" | Configuration field | Sets upper to "1.623". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 511 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 512 | name="right_elbow_pitch_link"&gt; | Configuration field | Sets name to "right_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 514 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 515 | xyz="0.000000 -0.085353 -0.000099" | Configuration field | Sets xyz to "0.000000 -0.085353 -0.000099". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 518 | value="1.02" /&gt; | Configuration field | Sets value to "1.02" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 520 | ixx="0.012869" | Configuration field | Sets ixx to "0.012869". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | iyy="0.000621" | Configuration field | Sets iyy to "0.000621". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | iyz="0.000024" | Configuration field | Sets iyz to "0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | izz="0.012798" /&gt; | Configuration field | Sets izz to "0.012798" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 527 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 528 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 529 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 532 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 533 | filename="meshes/AR3.STL" /&gt; | Configuration field | Sets filename to "meshes/AR3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 535 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 536 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 538 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 540 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 541 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 542 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 543 | xyz="0 -0.07 0" | Configuration field | Sets xyz to "0 -0.07 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 546 | &lt;cylinder radius="0.03" length="0.19" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 547 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 548 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 549 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 550 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 551 | name="right_elbow_pitch_joint" | Configuration field | Sets name to "right_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 554 | xyz="0.00025 -0.0605 0" | Configuration field | Sets xyz to "0.00025 -0.0605 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 557 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 559 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 561 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 563 | lower="-2.235" | Configuration field | Sets lower to "-2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | upper="2.235" | Configuration field | Sets upper to "2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 568 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 569 | name="right_elbow_yaw_link"&gt; | Configuration field | Sets name to "right_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 571 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 572 | xyz="-0.000107 0.11022 0.000587" | Configuration field | Sets xyz to "-0.000107 0.11022 0.000587". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 575 | value="0.329214" /&gt; | Configuration field | Sets value to "0.329214" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 577 | ixx="0.008159" | Configuration field | Sets ixx to "0.008159". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | ixy="0.000003" | Configuration field | Sets ixy to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | iyy="0.000215" | Configuration field | Sets iyy to "0.000215". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | iyz="-0.000017" | Configuration field | Sets iyz to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | izz="0.008131" /&gt; | Configuration field | Sets izz to "0.008131" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 584 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 585 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 586 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 589 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 590 | filename="meshes/right_hand_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hand_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 592 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 593 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 595 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 597 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 598 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 599 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 600 | xyz="0 -0.12 0" | Configuration field | Sets xyz to "0 -0.12 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 603 | &lt;cylinder radius="0.029" length="0.13" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 604 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 605 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 606 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 607 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 608 | name="right_elbow_yaw_joint" | Configuration field | Sets name to "right_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 611 | xyz="0 -0.1471 0" | Configuration field | Sets xyz to "0 -0.1471 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 614 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 616 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 618 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 620 | lower="-1.658" | Configuration field | Sets lower to "-1.658". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | upper="2.077" | Configuration field | Sets upper to "2.077". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 625 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 626 | name="waist_yaw_link"&gt; | Configuration field | Sets name to "waist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 628 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 629 | xyz="0.002284 0.000003 0.007301" | Configuration field | Sets xyz to "0.002284 0.000003 0.007301". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 632 | value="2.581" /&gt; | Configuration field | Sets value to "2.581" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 634 | ixx="0.005289" | Configuration field | Sets ixx to "0.005289". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | ixz="0.000207" | Configuration field | Sets ixz to "0.000207". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | iyy="0.005299" | Configuration field | Sets iyy to "0.005299". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | izz="0.004821" /&gt; | Configuration field | Sets izz to "0.004821" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 641 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 642 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 643 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 646 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 647 | filename="meshes/Waist.STL" /&gt; | Configuration field | Sets filename to "meshes/Waist.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 649 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 650 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 652 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 654 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 655 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 656 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 657 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 660 | &lt;cylinder radius="0.06" length="0.1" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 661 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 662 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 663 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 664 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 665 | name="waist_yaw_joint" | Configuration field | Sets name to "waist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 668 | xyz="0.0625 0 -0.1155" | Configuration field | Sets xyz to "0.0625 0 -0.1155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 671 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 673 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 675 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 677 | lower="-1.012" | Configuration field | Sets lower to "-1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | upper="1.012" | Configuration field | Sets upper to "1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 682 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 683 | name="left_hip_pitch_link"&gt; | Configuration field | Sets name to "left_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 685 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 686 | xyz="0.000534 -0.007296 -0.018083" | Configuration field | Sets xyz to "0.000534 -0.007296 -0.018083". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 689 | value="1.021" /&gt; | Configuration field | Sets value to "1.021" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 690 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 691 | ixx="0.001805" | Configuration field | Sets ixx to "0.001805". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | ixy="0.000006" | Configuration field | Sets ixy to "0.000006". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | ixz="-0.000015" | Configuration field | Sets ixz to "-0.000015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | iyy="0.001421" | Configuration field | Sets iyy to "0.001421". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | iyz="0.000080" | Configuration field | Sets iyz to "0.000080". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | izz="0.001292" /&gt; | Configuration field | Sets izz to "0.001292" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 698 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 699 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 700 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 703 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 704 | filename="meshes/Hip_Pitch_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Pitch_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 705 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 706 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 707 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 709 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 711 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 712 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 713 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 714 | xyz="-0.002 0 -0.02" | Configuration field | Sets xyz to "-0.002 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 717 | &lt;cylinder radius="0.045" length="0.085" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 718 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 719 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 720 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 721 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 722 | name="left_hip_pitch_joint" | Configuration field | Sets name to "left_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 723 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 725 | xyz="0 0.106 0" | Configuration field | Sets xyz to "0 0.106 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 726 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 728 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 730 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 732 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 734 | lower="-2.967" | Configuration field | Sets lower to "-2.967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | upper="2.191" | Configuration field | Sets upper to "2.191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | effort="98.8" | Configuration field | Sets effort to "98.8". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | velocity="15.29" /&gt; | Configuration field | Sets velocity to "15.29" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 739 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 740 | name="left_hip_roll_link"&gt; | Configuration field | Sets name to "left_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 742 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 743 | xyz="0.001101 0.000024 -0.053750" | Configuration field | Sets xyz to "0.001101 0.000024 -0.053750". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 746 | value="0.385" /&gt; | Configuration field | Sets value to "0.385" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 747 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 748 | ixx="0.001517" | Configuration field | Sets ixx to "0.001517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | iyy="0.001743" | Configuration field | Sets iyy to "0.001743". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 752 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | izz="0.000515" /&gt; | Configuration field | Sets izz to "0.000515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 755 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 756 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 757 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 760 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 761 | filename="meshes/Hip_Roll_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Roll_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 763 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 764 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 766 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 768 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 769 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 770 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 771 | xyz="0 0 -0.11" | Configuration field | Sets xyz to "0 0 -0.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 774 | &lt;cylinder radius="0.045" length="0.08" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 775 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 776 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 777 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 778 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 779 | name="left_hip_roll_joint" | Configuration field | Sets name to "left_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 781 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 782 | xyz="0 0 -0.02" | Configuration field | Sets xyz to "0 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 785 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 787 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 789 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 791 | lower="-0.363" | Configuration field | Sets lower to "-0.363". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | upper="1.536" | Configuration field | Sets upper to "1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 796 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 797 | name="left_hip_yaw_link"&gt; | Configuration field | Sets name to "left_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 799 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 800 | xyz="-0.007233 0.000206 -0.089184" | Configuration field | Sets xyz to "-0.007233 0.000206 -0.089184". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 803 | value="2.166" /&gt; | Configuration field | Sets value to "2.166" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 805 | ixx="0.025108" | Configuration field | Sets ixx to "0.025108". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | ixy="-0.000007" | Configuration field | Sets ixy to "-0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | ixz="0.002094" | Configuration field | Sets ixz to "0.002094". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | iyy="0.025733" | Configuration field | Sets iyy to "0.025733". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | iyz="-0.000050" | Configuration field | Sets iyz to "-0.000050". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 810 | izz="0.002787" /&gt; | Configuration field | Sets izz to "0.002787" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 812 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 813 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 814 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 817 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 818 | filename="meshes/Hip_Yaw_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Yaw_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 820 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 821 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 822 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 823 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 825 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 826 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 827 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 828 | xyz="-0.015 0 -0.135" | Configuration field | Sets xyz to "-0.015 0 -0.135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 831 | &lt;cylinder radius="0.055" length="0.09" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 832 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 833 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 834 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 835 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 836 | name="left_hip_yaw_joint" | Configuration field | Sets name to "left_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 839 | xyz="0 0 -0.081854" | Configuration field | Sets xyz to "0 0 -0.081854". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 842 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 844 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 846 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 848 | lower="-1.076" | Configuration field | Sets lower to "-1.076". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | upper="1.062" | Configuration field | Sets upper to "1.062". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 853 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 854 | name="left_knee_pitch_link"&gt; | Configuration field | Sets name to "left_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 856 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 857 | xyz="-0.006012 0.000259 -0.124318" | Configuration field | Sets xyz to "-0.006012 0.000259 -0.124318". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 860 | value="1.82" /&gt; | Configuration field | Sets value to "1.82" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 861 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 862 | ixx="0.034618" | Configuration field | Sets ixx to "0.034618". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | ixy="0.000011" | Configuration field | Sets ixy to "0.000011". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | ixz="0.001561" | Configuration field | Sets ixz to "0.001561". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | iyy="0.034539" | Configuration field | Sets iyy to "0.034539". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | iyz="0.000197" | Configuration field | Sets iyz to "0.000197". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | izz="0.001934" /&gt; | Configuration field | Sets izz to "0.001934" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 869 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 870 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 871 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 874 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 875 | filename="meshes/Shank_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Shank_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 877 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 878 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 880 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 882 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 883 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 884 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 885 | xyz="0 0 -0.15" | Configuration field | Sets xyz to "0 0 -0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 888 | &lt;box size="0.1 0.08 0.14" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 889 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 890 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 891 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 892 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 893 | name="left_knee_pitch_joint" | Configuration field | Sets name to "left_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 896 | xyz="-0.014 0 -0.134" | Configuration field | Sets xyz to "-0.014 0 -0.134". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 899 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 901 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 903 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 905 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | upper="2.145" | Configuration field | Sets upper to "2.145". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | effort="130.5" | Configuration field | Sets effort to "130.5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | velocity="14.76" /&gt; | Configuration field | Sets velocity to "14.76" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 910 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 911 | name="left_ankle_pitch_link"&gt; | Configuration field | Sets name to "left_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 913 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 914 | xyz="-0.003722 0.000000 -0.007981" | Configuration field | Sets xyz to "-0.003722 0.000000 -0.007981". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 915 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 916 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 917 | value="0.073" /&gt; | Configuration field | Sets value to "0.073" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 919 | ixx="0.000012" | Configuration field | Sets ixx to "0.000012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | ixz="0.000003" | Configuration field | Sets ixz to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | iyy="0.000029" | Configuration field | Sets iyy to "0.000029". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 924 | izz="0.000025" /&gt; | Configuration field | Sets izz to "0.000025" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 926 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 927 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 928 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 929 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 931 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 932 | filename="meshes/Ankle_Cross_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Ankle_Cross_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 934 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 935 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 937 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 939 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 940 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 941 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 942 | name="left_ankle_pitch_joint" | Configuration field | Sets name to "left_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 943 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 945 | xyz="0 0 -0.28" | Configuration field | Sets xyz to "0 0 -0.28". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 948 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 950 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 952 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 954 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | upper="0.35" | Configuration field | Sets upper to "0.35". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 956 | effort="73.1" | Configuration field | Sets effort to "73.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 957 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 958 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 959 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 960 | name="left_ankle_roll_link"&gt; | Configuration field | Sets name to "left_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 961 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 962 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 963 | xyz="-0.000249 0.000000 -0.009140" | Configuration field | Sets xyz to "-0.000249 0.000000 -0.009140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 964 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 965 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 966 | value="0.685" /&gt; | Configuration field | Sets value to "0.685" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 968 | ixx="0.001738" | Configuration field | Sets ixx to "0.001738". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | ixz="-0.000147" | Configuration field | Sets ixz to "-0.000147". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | iyy="0.002385" | Configuration field | Sets iyy to "0.002385". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 972 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | izz="0.002671" /&gt; | Configuration field | Sets izz to "0.002671" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 974 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 975 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 976 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 977 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 978 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 979 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 980 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 981 | filename="meshes/left_foot_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_foot_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 982 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 983 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 984 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 985 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 986 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 987 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 988 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 989 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 990 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 991 | xyz="0.0101079 0 -0.0214208" | Configuration field | Sets xyz to "0.0101079 0 -0.0214208". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 992 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 993 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 994 | &lt;box size="0.224868 0.1 0.04366" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 995 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 996 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 997 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 998 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 999 | name="left_ankle_roll_joint" | Configuration field | Sets name to "left_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1000 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1002 | xyz="0 0.00025 -0.012" | Configuration field | Sets xyz to "0 0.00025 -0.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1005 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1006 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1007 | link="left_ankle_roll_link" /&gt; | Configuration field | Sets link to "left_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1009 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1010 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1011 | lower="-0.44" | Configuration field | Sets lower to "-0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1012 | upper="0.44" | Configuration field | Sets upper to "0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | effort="17.2" | Configuration field | Sets effort to "17.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1015 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1016 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1017 | name="right_hip_pitch_link"&gt; | Configuration field | Sets name to "right_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1018 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1019 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1020 | xyz="0.000534 0.007514 -0.018082" | Configuration field | Sets xyz to "0.000534 0.007514 -0.018082". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1021 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1023 | value="1.021" /&gt; | Configuration field | Sets value to "1.021" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1024 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1025 | ixx="0.001805" | Configuration field | Sets ixx to "0.001805". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | ixy="-0.000008" | Configuration field | Sets ixy to "-0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1027 | ixz="-0.000015" | Configuration field | Sets ixz to "-0.000015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1028 | iyy="0.001421" | Configuration field | Sets iyy to "0.001421". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1029 | iyz="-0.000085" | Configuration field | Sets iyz to "-0.000085". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1030 | izz="0.001292" /&gt; | Configuration field | Sets izz to "0.001292" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1031 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1032 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1033 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1034 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1036 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1037 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1038 | filename="meshes/Hip_Pitch_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Pitch_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1040 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1041 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1043 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1045 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1046 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1047 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1048 | xyz="-0.002 0 -0.02" | Configuration field | Sets xyz to "-0.002 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1050 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1051 | &lt;cylinder radius="0.045" length="0.085" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1052 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1053 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1054 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1055 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1056 | name="right_hip_pitch_joint" | Configuration field | Sets name to "right_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1057 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1059 | xyz="0 -0.106 0" | Configuration field | Sets xyz to "0 -0.106 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1060 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1061 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1062 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1063 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1064 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1065 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1066 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1067 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1068 | lower="-2.967" | Configuration field | Sets lower to "-2.967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1069 | upper="2.191" | Configuration field | Sets upper to "2.191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1070 | effort="98.8" | Configuration field | Sets effort to "98.8". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1071 | velocity="15.29" /&gt; | Configuration field | Sets velocity to "15.29" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1073 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1074 | name="right_hip_roll_link"&gt; | Configuration field | Sets name to "right_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1075 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1076 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1077 | xyz="0.001099 0.000024 -0.053748" | Configuration field | Sets xyz to "0.001099 0.000024 -0.053748". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1079 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1080 | value="0.385" /&gt; | Configuration field | Sets value to "0.385" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1081 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1082 | ixx="0.001517" | Configuration field | Sets ixx to "0.001517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1083 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1084 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | iyy="0.001743" | Configuration field | Sets iyy to "0.001743". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1087 | izz="0.000515" /&gt; | Configuration field | Sets izz to "0.000515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1089 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1090 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1091 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1092 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1093 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1094 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1095 | filename="meshes/Hip_Roll_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Roll_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1096 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1097 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1098 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1099 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1100 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1102 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1103 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1104 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1105 | xyz="0 0 -0.11" | Configuration field | Sets xyz to "0 0 -0.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1106 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1107 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1108 | &lt;cylinder radius="0.045" length="0.08" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1109 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1110 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1111 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1112 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1113 | name="right_hip_roll_joint" | Configuration field | Sets name to "right_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1114 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1116 | xyz="0 0 -0.02" | Configuration field | Sets xyz to "0 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1117 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1118 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1119 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1121 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1123 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1124 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1125 | lower="-1.536" | Configuration field | Sets lower to "-1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1126 | upper="0.363" | Configuration field | Sets upper to "0.363". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1127 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1128 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1129 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1130 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1131 | name="right_hip_yaw_link"&gt; | Configuration field | Sets name to "right_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1132 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1133 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1134 | xyz="-0.007191 -0.000149 -0.089220" | Configuration field | Sets xyz to "-0.007191 -0.000149 -0.089220". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1136 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1137 | value="2.17" /&gt; | Configuration field | Sets value to "2.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1138 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1139 | ixx="0.025137" | Configuration field | Sets ixx to "0.025137". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1140 | ixy="0.000006" | Configuration field | Sets ixy to "0.000006". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1141 | ixz="0.002086" | Configuration field | Sets ixz to "0.002086". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1142 | iyy="0.025762" | Configuration field | Sets iyy to "0.025762". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | iyz="0.000044" | Configuration field | Sets iyz to "0.000044". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1144 | izz="0.002787" /&gt; | Configuration field | Sets izz to "0.002787" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1145 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1146 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1147 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1148 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1150 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1151 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1152 | filename="meshes/Hip_Yaw_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Yaw_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1154 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1155 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1157 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1158 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1159 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1160 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1161 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1162 | xyz="-0.015 0 -0.135" | Configuration field | Sets xyz to "-0.015 0 -0.135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1163 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1164 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1165 | &lt;cylinder radius="0.055" length="0.09" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1166 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1167 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1168 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1169 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1170 | name="right_hip_yaw_joint" | Configuration field | Sets name to "right_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1171 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1172 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1173 | xyz="0 0 -0.081854" | Configuration field | Sets xyz to "0 0 -0.081854". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1176 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1177 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1178 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1180 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1181 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1182 | lower="-1.076" | Configuration field | Sets lower to "-1.076". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | upper="1.062" | Configuration field | Sets upper to "1.062". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1185 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1186 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1187 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1188 | name="right_knee_pitch_link"&gt; | Configuration field | Sets name to "right_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1189 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1190 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1191 | xyz="-0.005741 -0.000541 -0.122602" | Configuration field | Sets xyz to "-0.005741 -0.000541 -0.122602". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1193 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1194 | value="1.82" /&gt; | Configuration field | Sets value to "1.82" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1195 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1196 | ixx="0.035098" | Configuration field | Sets ixx to "0.035098". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1197 | ixy="-0.000009" | Configuration field | Sets ixy to "-0.000009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1198 | ixz="0.001554" | Configuration field | Sets ixz to "0.001554". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1199 | iyy="0.034958" | Configuration field | Sets iyy to "0.034958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1200 | iyz="-0.000086" | Configuration field | Sets iyz to "-0.000086". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1201 | izz="0.002039" /&gt; | Configuration field | Sets izz to "0.002039" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1202 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1203 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1204 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1205 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1207 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1208 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1209 | filename="meshes/Shank_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Shank_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1210 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1211 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1212 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1214 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1216 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1217 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1218 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1219 | xyz="0 0 -0.15" | Configuration field | Sets xyz to "0 0 -0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1221 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1222 | &lt;box size="0.1 0.08 0.14" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1223 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1224 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1225 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1226 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1227 | name="right_knee_pitch_joint" | Configuration field | Sets name to "right_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1228 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1229 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1230 | xyz="-0.014 0 -0.134" | Configuration field | Sets xyz to "-0.014 0 -0.134". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1231 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1232 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1233 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1235 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1236 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1237 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1239 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | upper="2.145" | Configuration field | Sets upper to "2.145". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1241 | effort="130.5" | Configuration field | Sets effort to "130.5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1242 | velocity="14.76" /&gt; | Configuration field | Sets velocity to "14.76" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1243 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1244 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1245 | name="right_ankle_pitch_link"&gt; | Configuration field | Sets name to "right_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1246 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1247 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1248 | xyz="-0.003722 0.000000 -0.007981" | Configuration field | Sets xyz to "-0.003722 0.000000 -0.007981". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1250 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1251 | value="0.073" /&gt; | Configuration field | Sets value to "0.073" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1252 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1253 | ixx="0.000012" | Configuration field | Sets ixx to "0.000012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1255 | ixz="0.000003" | Configuration field | Sets ixz to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1256 | iyy="0.000029" | Configuration field | Sets iyy to "0.000029". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1257 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1258 | izz="0.000025" /&gt; | Configuration field | Sets izz to "0.000025" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1259 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1260 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1261 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1262 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1263 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1265 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1266 | filename="meshes/Ankle_Cross_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Ankle_Cross_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1268 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1269 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1270 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1271 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1273 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1274 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1275 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1276 | name="right_ankle_pitch_joint" | Configuration field | Sets name to "right_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1277 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1279 | xyz="0 0 -0.28" | Configuration field | Sets xyz to "0 0 -0.28". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1280 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1282 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1283 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1284 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1285 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1286 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1287 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1288 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | upper="0.35" | Configuration field | Sets upper to "0.35". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1290 | effort="73.1" | Configuration field | Sets effort to "73.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1291 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1292 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1293 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1294 | name="right_ankle_roll_link"&gt; | Configuration field | Sets name to "right_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1295 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1296 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1297 | xyz="-0.000248 0.000000 -0.009140" | Configuration field | Sets xyz to "-0.000248 0.000000 -0.009140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1298 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1299 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1300 | value="0.685" /&gt; | Configuration field | Sets value to "0.685" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1301 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1302 | ixx="0.001738" | Configuration field | Sets ixx to "0.001738". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1303 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | ixz="-0.000147" | Configuration field | Sets ixz to "-0.000147". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1305 | iyy="0.002385" | Configuration field | Sets iyy to "0.002385". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1306 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1307 | izz="0.002671" /&gt; | Configuration field | Sets izz to "0.002671" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1308 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1309 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1310 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1311 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1312 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1313 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1314 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1315 | filename="meshes/right_foot_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_foot_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1316 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1317 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1318 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1320 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1322 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1323 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1324 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1325 | xyz="0.0101079 0 -0.0214208" | Configuration field | Sets xyz to "0.0101079 0 -0.0214208". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1326 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1327 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1328 | &lt;box size="0.224868 0.1 0.04366" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1329 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1330 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1331 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1332 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1333 | name="right_ankle_roll_joint" | Configuration field | Sets name to "right_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1334 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1335 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1336 | xyz="0 -0.00025 -0.012" | Configuration field | Sets xyz to "0 -0.00025 -0.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1337 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1338 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1339 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1340 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1341 | link="right_ankle_roll_link" /&gt; | Configuration field | Sets link to "right_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1342 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1343 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1344 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1345 | lower="-0.44" | Configuration field | Sets lower to "-0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1346 | upper="0.44" | Configuration field | Sets upper to "0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | effort="17.2" | Configuration field | Sets effort to "17.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1348 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1349 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1351 | &lt;link name="head_realsense_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1352 | &lt;joint name="head_realsense_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1353 | &lt;origin xyz="0.063961 -0.0115 0.108406" rpy="-1.71042267 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1354 | &lt;parent link="aahead_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1355 | &lt;child link="head_realsense_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1356 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1357 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-6a23a4aa8c27fd"></a>

#### 10.212 Booster_T2/assets/booster_assets/robots/T1/T1_23dof.xml

- Package and format — · xml · mode depends on caller. 216 lines.
- Role T1 23dof — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <mujoco model="T1">
    2    <compiler angle="radian" meshdir="meshes/" autolimits="true"/>
    3  
    4    <asset>
    5      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/>
    6      <texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/>
    7      <material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/>
    8  
    9      <mesh name="Trunk" file="Trunk.STL"/>
   10      <mesh name="H1" file="H1.STL"/>
   11      <mesh name="H2" file="H2.STL"/>
   12      <mesh name="AL1" file="AL1.STL"/>
   13      <mesh name="AL2" file="AL2.STL"/>
   14      <mesh name="AL3" file="AL3.STL"/>
   15      <mesh name="left_hand_link" file="left_hand_link.STL"/>
   16      <mesh name="AR1" file="AR1.STL"/>
   17      <mesh name="AR2" file="AR2.STL"/>
   18      <mesh name="AR3" file="AR3.STL"/>
   19      <mesh name="right_hand_link" file="right_hand_link.STL"/>
   20      <mesh name="Waist" file="Waist.STL"/>
   21      <mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL"/>
   22      <mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL"/>
   23      <mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL"/>
   24      <mesh name="Shank_Left" file="Shank_Left.STL"/>
   25      <mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL"/>
   26      <mesh name="left_foot_link" file="left_foot_link.STL"/>
   27      <mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL"/>
   28      <mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL"/>
   29      <mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL"/>
   30      <mesh name="Shank_Right" file="Shank_Right.STL"/>
   31      <mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL"/>
   32      <mesh name="right_foot_link" file="right_foot_link.STL"/>
   33      <mesh name="Logo" file="Logo.STL"/>
   34    </asset>
   35  
   36    <worldbody>
   37      <light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" />
   38      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   39      <geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/>
   40  
   41      <body name="trunk" pos="0 0 0.7">
   42        <inertial pos="0.055138 -1.42184e-06 0.105043" quat="0.999959 1.39867e-05 -0.00902028 -1.39205e-05" mass="11.7016" diaginertia="0.0915734 0.0768118 0.0556067"/>
   43        <site name='imu' size='0.01' pos='0.0 0.0 0.0' />
   44        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false"/>
   45        <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Trunk"/>
   46        <geom size="0.085 0.09 0.145" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0."/>
   47        <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/>
   48        <body name="aahead_yaw_link" pos="0.0625 0 0.243">
   49          <inertial pos="-0.000508 -0.001403 0.057432" quat="0.763881 -0.0132172 0.00173419 0.645219" mass="0.44391" diaginertia="0.000241549 0.00022351 0.000149941"/>
   50          <joint name="aahead_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.309 1.309" armature="0.0018"/>
   51          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H1"/>
   52          <geom size="0.025 0.035" pos="0 0 0.06" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   53          <body name="aahead_pitch_link" pos="0 0 0.06185">
   54            <inertial pos="0.007802 0.001262 0.098631" quat="0.988453 0.106172 -0.0745686 -0.0782786" mass="0.631019" diaginertia="0.00203553 0.00192467 0.00172381"/>
   55            <joint name="aahead_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.35 0.96" armature="0.0018"/>
   56            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H2"/>
   57            <geom size="0.08" pos="0.01 0 0.11" rgba="0.4 0.4 0.4 0.5"/>
   58            <body name="head_realsense_rgb_link" pos="0.063961 -0.0115 0.108406" quat="0.46390386 -0.53366035 0.53366018 -0.46390371"/>
   59          </body>
   60        </body>
   61        <body name="left_shoulder_pitch_link" pos="0.0575 0.1063 0.219" quat="1 0 0.000440565 0">
   62          <inertial pos="-0.000677 0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/>
   63          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/>
   64          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AL1"/>
   65          <geom size="0.03 0.035" pos="0 0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
   66          <body name="left_shoulder_roll_link" pos="0 0.047 0">
   67            <inertial pos="0.003862 0.037976 0" quat="0.487991 0.511727 -0.487991 0.511727" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/>
   68            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.623 1.736" armature="0.0282528"/>
   69            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL2"/>
   70            <body name="left_elbow_pitch_link" pos="0.00025 0.0605 0">
   71              <inertial pos="0 0.085353 -9.9e-05" quat="0.70641 0.707803 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/>
   72              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/>
   73              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL3"/>
   74              <geom size="0.03 0.095" pos="0 0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   75              <body name="left_elbow_yaw_link" pos="0 0.1471 0">
   76                <inertial pos="-0.000107344 0.11022 0.00058741" quat="0.707869 0.706344 -5.3547e-05 -0.000214933" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/>
   77                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.077 1.658" armature="0.0282528"/>
   78                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_hand_link"/>
   79                <geom size="0.029 0.065" pos="0 0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   80                <geom size="0.031" pos="0 0.216 0"/>
   81              </body>
   82            </body>
   83          </body>
   84        </body>
   85        <body name="right_shoulder_pitch_link" pos="0.0575 -0.1063 0.219" quat="1 0 0.000440565 0">
   86          <inertial pos="-0.000677 -0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/>
   87          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/>
   88          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AR1"/>
   89          <geom size="0.03 0.035" pos="0 -0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
   90          <body name="right_shoulder_roll_link" pos="0 -0.047 0">
   91            <inertial pos="0.003862 -0.037976 0" quat="0.511727 0.487991 -0.511727 0.487991" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/>
   92            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.736 1.623" armature="0.0282528"/>
   93            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR2"/>
   94            <body name="right_elbow_pitch_link" pos="0.00025 -0.0605 0">
   95              <inertial pos="0 -0.085353 -9.9e-05" quat="0.707803 0.70641 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/>
   96              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/>
   97              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR3"/>
   98              <geom size="0.03 0.095" pos="0 -0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   99              <body name="right_elbow_yaw_link" pos="0 -0.1471 0">
  100                <inertial pos="-0.000107344 -0.11022 0.00058741" quat="0.706344 0.707869 0.000214933 5.3547e-05" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/>
  101                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.658 2.077" armature="0.0282528"/>
  102                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_hand_link"/>
  103                <geom size="0.029 0.065" pos="0 -0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  104                <geom size="0.031" pos="0 -0.216 0"/>
  105              </body>
  106            </body>
  107          </body>
  108        </body>
  109        <body name="waist_yaw_link" pos="0.0625 0 -0.1155">
  110          <inertial pos="0.002284 3e-06 0.007301" quat="0.983649 0.000360386 -0.180076 0.00269791" mass="2.581" diaginertia="0.00536742 0.005299 0.00474258"/>
  111          <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.012 1.012" armature="0.0478125"/>
  112          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Waist"/>
  113          <geom size="0.06 0.05" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  114          <body name="left_hip_pitch_link" pos="0 0.106 0">
  115            <inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327"/>
  116            <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/>
  117            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Left"/>
  118            <geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
  119            <body name="left_hip_roll_link" pos="0 0 -0.02">
  120              <inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/>
  121              <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.363 1.536" armature="0.0478125"/>
  122              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Left"/>
  123              <geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  124              <body name="left_hip_yaw_link" pos="0 0 -0.081854">
  125                <inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215"/>
  126                <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/>
  127                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Left"/>
  128                <geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  129                <body name="left_knee_pitch_link" pos="-0.014 0 -0.134">
  130                  <inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844"/>
  131                  <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/>
  132                  <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Left"/>
  133                  <geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/>
  134                  <body name="left_ankle_pitch_link" pos="0 0 -0.28">
  135                    <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/>
  136                    <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" armature="0.0679104"/>
  137                    <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Left"/>
  138                    <body name="left_ankle_roll_link" pos="0 0.00025 -0.012">
  139                      <inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/>
  140                      <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" armature="0.02037312"/>
  141                      <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_foot_link"/>
  142                      <geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/>
  143                    </body>
  144                  </body>
  145                </body>
  146              </body>
  147            </body>
  148          </body>
  149          <body name="right_hip_pitch_link" pos="0 -0.106 0">
  150            <inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928"/>
  151            <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/>
  152            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Right"/>
  153            <geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
  154            <body name="right_hip_roll_link" pos="0 0 -0.02">
  155              <inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/>
  156              <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.536 0.363" armature="0.0478125"/>
  157              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Right"/>
  158              <geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  159              <body name="right_hip_yaw_link" pos="0 0 -0.081854">
  160                <inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389"/>
  161                <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/>
  162                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Right"/>
  163                <geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  164                <body name="right_knee_pitch_link" pos="-0.014 0 -0.134">
  165                  <inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589"/>
  166                  <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/>
  167                  <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Right"/>
  168                  <geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/>
  169                  <body name="right_ankle_pitch_link" pos="0 0 -0.28">
  170                    <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/>
  171                    <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" armature="0.0679104"/>
  172                    <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Right"/>
  173                    <body name="right_ankle_roll_link" pos="0 -0.00025 -0.012">
  174                      <inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/>
  175                      <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" armature="0.02037312"/>
  176                      <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_foot_link"/>
  177                      <geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/>
  178                    </body>
  179                  </body>
  180                </body>
  181              </body>
  182            </body>
  183          </body>
  184        </body>
  185      </body>
  186    </worldbody>
  187    <actuator>
  188      <motor name="aahead_yaw_joint" joint="aahead_yaw_joint" forcerange="-7.0 7.0"/>
  189      <motor name="aahead_pitch_joint" joint="aahead_pitch_joint" forcerange="-7.0 7.0"/>
  190      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" forcerange="-38.3 38.3"/>
  191      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" forcerange="-38.3 38.3"/>
  192      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" forcerange="-38.3 38.3"/>
  193      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" forcerange="-38.3 38.3"/>
  194      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" forcerange="-38.3 38.3"/>
  195      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" forcerange="-38.3 38.3"/>
  196      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" forcerange="-38.3 38.3"/>
  197      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" forcerange="-38.3 38.3"/>
  198      <motor name="waist_yaw_joint" joint="waist_yaw_joint" forcerange="-68.0 68.0"/>
  199      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/>
  200      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/>
  201      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/>
  202      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/>
  203      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" forcerange="-73.1 73.1"/>
  204      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" forcerange="-17.2 17.2"/>
  205      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/>
  206      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/>
  207      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/>
  208      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/>
  209      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" forcerange="-73.1 73.1"/>
  210      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" forcerange="-17.2 17.2"/>
  211    </actuator>
  212    <sensor>
  213      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  214      <gyro name="angular-velocity" site="imu" noise="0.005" />
  215    </sensor>
  216  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;mujoco model="T1"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 2 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 5 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 6 | &lt;texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 7 | &lt;material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | &lt;mesh name="Trunk" file="Trunk.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 10 | &lt;mesh name="H1" file="H1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 11 | &lt;mesh name="H2" file="H2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 12 | &lt;mesh name="AL1" file="AL1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 13 | &lt;mesh name="AL2" file="AL2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 14 | &lt;mesh name="AL3" file="AL3.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 15 | &lt;mesh name="left_hand_link" file="left_hand_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="AR1" file="AR1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="AR2" file="AR2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="AR3" file="AR3.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="right_hand_link" file="right_hand_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="Waist" file="Waist.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="Shank_Left" file="Shank_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="left_foot_link" file="left_foot_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="Shank_Right" file="Shank_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="right_foot_link" file="right_foot_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="Logo" file="Logo.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 37 | &lt;light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 38 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 39 | &lt;geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | &lt;body name="trunk" pos="0 0 0.7"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 42 | &lt;inertial pos="0.055138 -1.42184e-06 0.105043" quat="0.999959 1.39867e-05 -0.00902028 -1.39205e-05" mass="11.7016" diaginertia="0.0915734 0.0768118 0.0556067"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 43 | &lt;site name='imu' size='0.01' pos='0.0 0.0 0.0' /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 44 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 45 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Trunk"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 46 | &lt;geom size="0.085 0.09 0.145" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 47 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 48 | &lt;body name="aahead_yaw_link" pos="0.0625 0 0.243"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 49 | &lt;inertial pos="-0.000508 -0.001403 0.057432" quat="0.763881 -0.0132172 0.00173419 0.645219" mass="0.44391" diaginertia="0.000241549 0.00022351 0.000149941"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 50 | &lt;joint name="aahead_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.309 1.309" armature="0.0018"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 51 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 52 | &lt;geom size="0.025 0.035" pos="0 0 0.06" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 53 | &lt;body name="aahead_pitch_link" pos="0 0 0.06185"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 54 | &lt;inertial pos="0.007802 0.001262 0.098631" quat="0.988453 0.106172 -0.0745686 -0.0782786" mass="0.631019" diaginertia="0.00203553 0.00192467 0.00172381"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 55 | &lt;joint name="aahead_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.35 0.96" armature="0.0018"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 56 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 57 | &lt;geom size="0.08" pos="0.01 0 0.11" rgba="0.4 0.4 0.4 0.5"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 58 | &lt;body name="head_realsense_rgb_link" pos="0.063961 -0.0115 0.108406" quat="0.46390386 -0.53366035 0.53366018 -0.46390371"/&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 59 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 60 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 61 | &lt;body name="left_shoulder_pitch_link" pos="0.0575 0.1063 0.219" quat="1 0 0.000440565 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 62 | &lt;inertial pos="-0.000677 0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 63 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 64 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AL1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 65 | &lt;geom size="0.03 0.035" pos="0 0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 66 | &lt;body name="left_shoulder_roll_link" pos="0 0.047 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 67 | &lt;inertial pos="0.003862 0.037976 0" quat="0.487991 0.511727 -0.487991 0.511727" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 68 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.623 1.736" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 69 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 70 | &lt;body name="left_elbow_pitch_link" pos="0.00025 0.0605 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 71 | &lt;inertial pos="0 0.085353 -9.9e-05" quat="0.70641 0.707803 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 72 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 73 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL3"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 74 | &lt;geom size="0.03 0.095" pos="0 0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 75 | &lt;body name="left_elbow_yaw_link" pos="0 0.1471 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 76 | &lt;inertial pos="-0.000107344 0.11022 0.00058741" quat="0.707869 0.706344 -5.3547e-05 -0.000214933" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 77 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.077 1.658" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 78 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_hand_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 79 | &lt;geom size="0.029 0.065" pos="0 0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 80 | &lt;geom size="0.031" pos="0 0.216 0"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 81 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 82 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 83 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 84 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 85 | &lt;body name="right_shoulder_pitch_link" pos="0.0575 -0.1063 0.219" quat="1 0 0.000440565 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 86 | &lt;inertial pos="-0.000677 -0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 87 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 88 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AR1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;geom size="0.03 0.035" pos="0 -0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 90 | &lt;body name="right_shoulder_roll_link" pos="0 -0.047 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;inertial pos="0.003862 -0.037976 0" quat="0.511727 0.487991 -0.511727 0.487991" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 92 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.736 1.623" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 93 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 94 | &lt;body name="right_elbow_pitch_link" pos="0.00025 -0.0605 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 95 | &lt;inertial pos="0 -0.085353 -9.9e-05" quat="0.707803 0.70641 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 96 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 97 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR3"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 98 | &lt;geom size="0.03 0.095" pos="0 -0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;body name="right_elbow_yaw_link" pos="0 -0.1471 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 100 | &lt;inertial pos="-0.000107344 -0.11022 0.00058741" quat="0.706344 0.707869 0.000214933 5.3547e-05" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 101 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.658 2.077" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 102 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_hand_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 103 | &lt;geom size="0.029 0.065" pos="0 -0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 104 | &lt;geom size="0.031" pos="0 -0.216 0"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 105 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 106 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 107 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 108 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 109 | &lt;body name="waist_yaw_link" pos="0.0625 0 -0.1155"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;inertial pos="0.002284 3e-06 0.007301" quat="0.983649 0.000360386 -0.180076 0.00269791" mass="2.581" diaginertia="0.00536742 0.005299 0.00474258"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 111 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.012 1.012" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 112 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Waist"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 113 | &lt;geom size="0.06 0.05" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 114 | &lt;body name="left_hip_pitch_link" pos="0 0.106 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 116 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 117 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 118 | &lt;geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 119 | &lt;body name="left_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 120 | &lt;inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 121 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.363 1.536" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 122 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 123 | &lt;geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;body name="left_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 125 | &lt;inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 126 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 127 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 128 | &lt;geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 129 | &lt;body name="left_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 130 | &lt;inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 131 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 132 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 133 | &lt;geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 134 | &lt;body name="left_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 135 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 136 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" armature="0.0679104"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 137 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 138 | &lt;body name="left_ankle_roll_link" pos="0 0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 139 | &lt;inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 140 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" armature="0.02037312"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 141 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_foot_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 142 | &lt;geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 143 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 144 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 145 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 146 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 147 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 148 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 149 | &lt;body name="right_hip_pitch_link" pos="0 -0.106 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 150 | &lt;inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 151 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 152 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 153 | &lt;geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 154 | &lt;body name="right_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 155 | &lt;inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 156 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.536 0.363" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 157 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 158 | &lt;geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 159 | &lt;body name="right_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 160 | &lt;inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 161 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 162 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 163 | &lt;geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 164 | &lt;body name="right_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 165 | &lt;inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 166 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 167 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 168 | &lt;geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 169 | &lt;body name="right_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 170 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 171 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" armature="0.0679104"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 172 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 173 | &lt;body name="right_ankle_roll_link" pos="0 -0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" armature="0.02037312"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 176 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_foot_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 177 | &lt;geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 178 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 179 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 180 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 181 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 182 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 183 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 184 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 185 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 186 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 187 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 188 | &lt;motor name="aahead_yaw_joint" joint="aahead_yaw_joint" forcerange="-7.0 7.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 189 | &lt;motor name="aahead_pitch_joint" joint="aahead_pitch_joint" forcerange="-7.0 7.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 190 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 191 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 192 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 193 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 194 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 195 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 196 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 197 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 198 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 199 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 200 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 201 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 202 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 203 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" forcerange="-73.1 73.1"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 204 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" forcerange="-17.2 17.2"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 205 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 206 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 207 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 208 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 209 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" forcerange="-73.1 73.1"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 210 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" forcerange="-17.2 17.2"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 211 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 212 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 213 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 214 | &lt;gyro name="angular-velocity" site="imu" noise="0.005" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 215 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 216 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

<a id="f-7c98e5756fc065"></a>

#### 10.213 Booster_T2/assets/booster_assets/robots/T1/T1_23dof_parallel.xml

- Package and format — · xml · mode depends on caller. 274 lines.
- Role T1 23dof parallel — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version='1.0' encoding='utf-8'?>
    2  <mujoco model="T1_parallel">
    3    <compiler angle="radian" meshdir="meshes/" autolimits="true"/>
    4    <default>
    5      <geom solimp="0.90 0.95 0.001" solref="0.001 1"/>
    6    </default>
    7    <option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton"/>
    8    <asset>
    9      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/>
   10      <texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/>
   11      <material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/>
   12      <mesh name="Trunk" file="Trunk.STL"/>
   13      <mesh name="H1" file="H1.STL"/>
   14      <mesh name="H2" file="H2.STL"/>
   15      <mesh name="AL1" file="AL1.STL"/>
   16      <mesh name="AL2" file="AL2.STL"/>
   17      <mesh name="AL3" file="AL3.STL"/>
   18      <mesh name="left_hand_link" file="left_hand_link.STL"/>
   19      <mesh name="AR1" file="AR1.STL"/>
   20      <mesh name="AR2" file="AR2.STL"/>
   21      <mesh name="AR3" file="AR3.STL"/>
   22      <mesh name="right_hand_link" file="right_hand_link.STL"/>
   23      <mesh name="Waist" file="Waist.STL"/>
   24      <mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL"/>
   25      <mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL"/>
   26      <mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL"/>
   27      <mesh name="Shank_Left" file="Shank_Left.STL"/>
   28      <mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL"/>
   29      <mesh name="left_foot_link" file="left_foot_link.STL"/>
   30      <mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL"/>
   31      <mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL"/>
   32      <mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL"/>
   33      <mesh name="Shank_Right" file="Shank_Right.STL"/>
   34      <mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL"/>
   35      <mesh name="right_foot_link" file="right_foot_link.STL"/>
   36      <mesh name="Logo" file="Logo.STL"/>
   37    </asset>
   38    <worldbody>
   39      <light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" />
   40      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   41      <geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/>
   42      <body name="trunk" pos="0 0 0.7">
   43        <inertial pos="0.055138 -1.42184e-06 0.105043" quat="0.999959 1.39867e-05 -0.00902028 -1.39205e-05" mass="11.7016" diaginertia="0.0915734 0.0768118 0.0556067"/>
   44        <site name="imu" size="0.01" pos="0.0 0.0 0.0"/>
   45        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false"/>
   46        <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Trunk"/>
   47        <geom size="0.085 0.09 0.145" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0."/>
   48        <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/>
   49        <body name="aahead_yaw_link" pos="0.0625 0 0.243">
   50          <inertial pos="-0.000508 -0.001403 0.057432" quat="0.763881 -0.0132172 0.00173419 0.645219" mass="0.44391" diaginertia="0.000241549 0.00022351 0.000149941"/>
   51          <joint name="aahead_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.309 1.309" armature="0.0018"/>
   52          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H1"/>
   53          <geom size="0.025 0.035" pos="0 0 0.06" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   54          <body name="aahead_pitch_link" pos="0 0 0.06185">
   55            <inertial pos="0.007802 0.001262 0.098631" quat="0.988453 0.106172 -0.0745686 -0.0782786" mass="0.631019" diaginertia="0.00203553 0.00192467 0.00172381"/>
   56            <joint name="aahead_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.35 0.96" armature="0.0018"/>
   57            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H2"/>
   58            <geom size="0.08" pos="0.01 0 0.11" rgba="0.4 0.4 0.4 0.5"/>
   59          </body>
   60        </body>
   61        <body name="left_shoulder_pitch_link" pos="0.0575 0.1063 0.219" quat="1 0 0.000440565 0">
   62          <inertial pos="-0.000677 0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/>
   63          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/>
   64          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AL1"/>
   65          <geom size="0.03 0.035" pos="0 0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
   66          <body name="left_shoulder_roll_link" pos="0 0.047 0">
   67            <inertial pos="0.003862 0.037976 0" quat="0.487991 0.511727 -0.487991 0.511727" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/>
   68            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.623 1.736" armature="0.0282528"/>
   69            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL2"/>
   70            <body name="left_elbow_pitch_link" pos="0.00025 0.0605 0">
   71              <inertial pos="0 0.085353 -9.9e-05" quat="0.70641 0.707803 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/>
   72              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/>
   73              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL3"/>
   74              <geom size="0.03 0.095" pos="0 0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   75              <body name="left_elbow_yaw_link" pos="0 0.1471 0">
   76                <inertial pos="-0.000107344 0.11022 0.00058741" quat="0.707869 0.706344 -5.3547e-05 -0.000214933" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/>
   77                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.077 1.658" armature="0.0282528"/>
   78                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_hand_link"/>
   79                <geom size="0.029 0.065" pos="0 0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   80                <geom size="0.031" pos="0 0.216 0"/>
   81              </body>
   82            </body>
   83          </body>
   84        </body>
   85        <body name="right_shoulder_pitch_link" pos="0.0575 -0.1063 0.219" quat="1 0 0.000440565 0">
   86          <inertial pos="-0.000677 -0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/>
   87          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/>
   88          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AR1"/>
   89          <geom size="0.03 0.035" pos="0 -0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
   90          <body name="right_shoulder_roll_link" pos="0 -0.047 0">
   91            <inertial pos="0.003862 -0.037976 0" quat="0.511727 0.487991 -0.511727 0.487991" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/>
   92            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.736 1.623" armature="0.0282528"/>
   93            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR2"/>
   94            <body name="right_elbow_pitch_link" pos="0.00025 -0.0605 0">
   95              <inertial pos="0 -0.085353 -9.9e-05" quat="0.707803 0.70641 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/>
   96              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/>
   97              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR3"/>
   98              <geom size="0.03 0.095" pos="0 -0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
   99              <body name="right_elbow_yaw_link" pos="0 -0.1471 0">
  100                <inertial pos="-0.000107344 -0.11022 0.00058741" quat="0.706344 0.707869 0.000214933 5.3547e-05" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/>
  101                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.658 2.077" armature="0.0282528"/>
  102                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_hand_link"/>
  103                <geom size="0.029 0.065" pos="0 -0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  104                <geom size="0.031" pos="0 -0.216 0"/>
  105              </body>
  106            </body>
  107          </body>
  108        </body>
  109        <body name="waist_yaw_link" pos="0.0625 0 -0.1155">
  110          <inertial pos="0.002284 3e-06 0.007301" quat="0.983649 0.000360386 -0.180076 0.00269791" mass="2.581" diaginertia="0.00536742 0.005299 0.00474258"/>
  111          <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.012 1.012" armature="0.0478125"/>
  112          <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Waist"/>
  113          <geom size="0.06 0.05" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  114          <body name="left_hip_pitch_link" pos="0 0.106 0">
  115            <inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327"/>
  116            <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/>
  117            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Left"/>
  118            <geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
  119            <body name="left_hip_roll_link" pos="0 0 -0.02">
  120              <inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/>
  121              <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.363 1.536" armature="0.0478125"/>
  122              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Left"/>
  123              <geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  124              <body name="left_hip_yaw_link" pos="0 0 -0.081854">
  125                <inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215"/>
  126                <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/>
  127                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Left"/>
  128                <geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  129                <body name="left_knee_pitch_link" pos="-0.014 0 -0.134">
  130                  <inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844"/>
  131                  <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/>
  132                  <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Left"/>
  133                  <geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/>
  134                  <body name="left_ankle_pitch_link" pos="0 0 -0.28">
  135                    <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/>
  136                    <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" damping="0.2" armature="0"/>
  137                    <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Left"/>
  138                    <body name="left_ankle_roll_link" pos="0 0.00025 -0.012">
  139                      <inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/>
  140                      <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" damping="0.2" armature="0"/>
  141                      <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_foot_link"/>
  142                      <geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/>
  143                      <site name="left_ankle_a_anchor" pos="-0.0415 0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/>
  144                      <site name="left_ankle_b_anchor" pos="-0.0415 -0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/>
  145                    </body>
  146                  </body>
  147                  <body name="left_ankle_drive_a_body" pos="-0.014 0.02775 -0.096">
  148                    <inertial pos="0.021467968 0 0.00117318" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/>
  149                    <joint name="left_ankle_drive_a_joint" type="hinge" axis="0 1 0" range="-0.8187464729740654 1.0227913151109491" armature="0.0339552" damping="0.1"/>
  150                    <geom type="capsule" fromto="0 0 0 0.04293593596233938 0 0.002346359528693609" size="0.008" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/>
  151                    <site name="left_ankle_drive_a_tip" pos="0.04293593596233938 0 0.002346359528693609" size="0.004" rgba="0.85 0.35 0.25 1"/>
  152                    <body name="left_ankle_rod_a" pos="0.04293593596233938 0 0.002346359528693609">
  153                      <inertial pos="-0.03521796798116969 -0.000125 -0.0828231797643468" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/>
  154                      <joint name="left_ankle_rod_a_ball" type="ball" damping="0.01" armature="0.001"/>
  155                      <geom type="capsule" fromto="0 0 0 -0.07043593596233938 -0.0002500000000000002 -0.1656463595286936" size="0.005" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/>
  156                      <site name="left_ankle_rod_a_end" pos="-0.07043593596233938 -0.0002500000000000002 -0.1656463595286936" size="0.004" rgba="0.85 0.35 0.25 1"/>
  157                    </body>
  158                  </body>
  159                  <body name="left_ankle_drive_b_body" pos="-0.014 -0.02775 -0.156">
  160                    <inertial pos="0.021296689 0 -0.002949754" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/>
  161                    <joint name="left_ankle_drive_b_joint" type="hinge" axis="0 1 0" range="-0.6454320082084025 1.097331001571644" armature="0.0339552" damping="0.1"/>
  162                    <geom type="capsule" fromto="0 0 0 0.04259337754140823 0 -0.0058995075739472075" size="0.008" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/>
  163                    <site name="left_ankle_drive_b_tip" pos="0.04259337754140823 0 -0.0058995075739472075" size="0.004" rgba="0.25 0.45 0.85 1"/>
  164                    <body name="left_ankle_rod_b" pos="0.04259337754140823 0 -0.0058995075739472075">
  165                      <inertial pos="-0.03504668877070412 0.000125 -0.0487002462130264" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/>
  166                      <joint name="left_ankle_rod_b_ball" type="ball" damping="0.01" armature="0.001"/>
  167                      <geom type="capsule" fromto="0 0 0 -0.07009337754140824 0.0002500000000000002 -0.0974004924260528" size="0.005" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/>
  168                      <site name="left_ankle_rod_b_end" pos="-0.07009337754140824 0.0002500000000000002 -0.0974004924260528" size="0.004" rgba="0.25 0.45 0.85 1"/>
  169                    </body>
  170                  </body>
  171                </body>
  172              </body>
  173            </body>
  174          </body>
  175          <body name="right_hip_pitch_link" pos="0 -0.106 0">
  176            <inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928"/>
  177            <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/>
  178            <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Right"/>
  179            <geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/>
  180            <body name="right_hip_roll_link" pos="0 0 -0.02">
  181              <inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/>
  182              <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.536 0.363" armature="0.0478125"/>
  183              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Right"/>
  184              <geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  185              <body name="right_hip_yaw_link" pos="0 0 -0.081854">
  186                <inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389"/>
  187                <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/>
  188                <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Right"/>
  189                <geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/>
  190                <body name="right_knee_pitch_link" pos="-0.014 0 -0.134">
  191                  <inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589"/>
  192                  <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/>
  193                  <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Right"/>
  194                  <geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/>
  195                  <body name="right_ankle_pitch_link" pos="0 0 -0.28">
  196                    <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/>
  197                    <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" damping="0.2" armature="0"/>
  198                    <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Right"/>
  199                    <body name="right_ankle_roll_link" pos="0 -0.00025 -0.012">
  200                      <inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/>
  201                      <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" damping="0.2" armature="0"/>
  202                      <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_foot_link"/>
  203                      <geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/>
  204                      <site name="right_ankle_a_anchor" pos="-0.0415 -0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/>
  205                      <site name="right_ankle_b_anchor" pos="-0.0415 0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/>
  206                    </body>
  207                  </body>
  208                  <body name="right_ankle_drive_a_body" pos="-0.014 -0.02775 -0.096">
  209                    <inertial pos="0.021467968 0 0.00117318" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/>
  210                    <joint name="right_ankle_drive_a_joint" type="hinge" axis="0 1 0" range="-0.8187464729740654 1.0227913151109491" armature="0.0339552" damping="0.1"/>
  211                    <geom type="capsule" fromto="0 0 0 0.04293593596233938 0 0.002346359528693609" size="0.008" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/>
  212                    <site name="right_ankle_drive_a_tip" pos="0.04293593596233938 0 0.002346359528693609" size="0.004" rgba="0.85 0.35 0.25 1"/>
  213                    <body name="right_ankle_rod_a" pos="0.04293593596233938 0 0.002346359528693609">
  214                      <inertial pos="-0.03521796798116969 0.000125 -0.0828231797643468" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/>
  215                      <joint name="right_ankle_rod_a_ball" type="ball" damping="0.01" armature="0.001"/>
  216                      <geom type="capsule" fromto="0 0 0 -0.07043593596233938 0.0002500000000000002 -0.1656463595286936" size="0.005" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/>
  217                      <site name="right_ankle_rod_a_end" pos="-0.07043593596233938 0.0002500000000000002 -0.1656463595286936" size="0.004" rgba="0.85 0.35 0.25 1"/>
  218                    </body>
  219                  </body>
  220                  <body name="right_ankle_drive_b_body" pos="-0.014 0.02775 -0.156">
  221                    <inertial pos="0.021296689 0 -0.002949754" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/>
  222                    <joint name="right_ankle_drive_b_joint" type="hinge" axis="0 1 0" range="-0.6454320082084025 1.097331001571644" armature="0.0339552" damping="0.1"/>
  223                    <geom type="capsule" fromto="0 0 0 0.04259337754140823 0 -0.0058995075739472075" size="0.008" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/>
  224                    <site name="right_ankle_drive_b_tip" pos="0.04259337754140823 0 -0.0058995075739472075" size="0.004" rgba="0.25 0.45 0.85 1"/>
  225                    <body name="right_ankle_rod_b" pos="0.04259337754140823 0 -0.0058995075739472075">
  226                      <inertial pos="-0.03504668877070412 -0.000125 -0.0487002462130264" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/>
  227                      <joint name="right_ankle_rod_b_ball" type="ball" damping="0.01" armature="0.001"/>
  228                      <geom type="capsule" fromto="0 0 0 -0.07009337754140824 -0.0002500000000000002 -0.0974004924260528" size="0.005" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/>
  229                      <site name="right_ankle_rod_b_end" pos="-0.07009337754140824 -0.0002500000000000002 -0.0974004924260528" size="0.004" rgba="0.25 0.45 0.85 1"/>
  230                    </body>
  231                  </body>
  232                </body>
  233              </body>
  234            </body>
  235          </body>
  236        </body>
  237      </body>
  238    </worldbody>
  239    <equality>
  240      <connect name="left_ankle_a_loop" site1="left_ankle_rod_a_end" site2="left_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/>
  241      <connect name="left_ankle_b_loop" site1="left_ankle_rod_b_end" site2="left_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/>
  242      <connect name="right_ankle_a_loop" site1="right_ankle_rod_a_end" site2="right_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/>
  243      <connect name="right_ankle_b_loop" site1="right_ankle_rod_b_end" site2="right_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/>
  244    </equality>
  245    <actuator>
  246      <motor name="aahead_yaw_joint" joint="aahead_yaw_joint" forcerange="-7.0 7.0"/>
  247      <motor name="aahead_pitch_joint" joint="aahead_pitch_joint" forcerange="-7.0 7.0"/>
  248      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" forcerange="-38.3 38.3"/>
  249      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" forcerange="-38.3 38.3"/>
  250      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" forcerange="-38.3 38.3"/>
  251      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" forcerange="-38.3 38.3"/>
  252      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" forcerange="-38.3 38.3"/>
  253      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" forcerange="-38.3 38.3"/>
  254      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" forcerange="-38.3 38.3"/>
  255      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" forcerange="-38.3 38.3"/>
  256      <motor name="waist_yaw_joint" joint="waist_yaw_joint" forcerange="-68.0 68.0"/>
  257      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/>
  258      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/>
  259      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/>
  260      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/>
  261      <motor name="left_ankle_drive_a_joint" joint="left_ankle_drive_a_joint" forcerange="-43 43"/>
  262      <motor name="left_ankle_drive_b_joint" joint="left_ankle_drive_b_joint" forcerange="-43 43"/>
  263      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/>
  264      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/>
  265      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/>
  266      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/>
  267      <motor name="right_ankle_drive_a_joint" joint="right_ankle_drive_a_joint" forcerange="-43 43"/>
  268      <motor name="right_ankle_drive_b_joint" joint="right_ankle_drive_b_joint" forcerange="-43 43"/>
  269    </actuator>
  270    <sensor>
  271      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  272      <gyro name="angular-velocity" site="imu" noise="0.005" />
  273    </sensor>
  274  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version='1.0' encoding='utf-8'?&gt; | Statement / continuation | Contributes &lt;?xml version='1.0' encoding='utf-8'?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;mujoco model="T1_parallel"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 3 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 4 | &lt;default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 5 | &lt;geom solimp="0.90 0.95 0.001" solref="0.001 1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 6 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 7 | &lt;option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton"/&gt; | Markup element | Defines or closes the option element. | Parsed by the owning manifest, model or markup loader. | option |
| 8 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 9 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 10 | &lt;texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 11 | &lt;material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 12 | &lt;mesh name="Trunk" file="Trunk.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 13 | &lt;mesh name="H1" file="H1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 14 | &lt;mesh name="H2" file="H2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 15 | &lt;mesh name="AL1" file="AL1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="AL2" file="AL2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="AL3" file="AL3.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="left_hand_link" file="left_hand_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="AR1" file="AR1.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="AR2" file="AR2.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="AR3" file="AR3.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="right_hand_link" file="right_hand_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="Waist" file="Waist.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="Shank_Left" file="Shank_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="left_foot_link" file="left_foot_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="Shank_Right" file="Shank_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 35 | &lt;mesh name="right_foot_link" file="right_foot_link.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 36 | &lt;mesh name="Logo" file="Logo.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 38 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 39 | &lt;light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 40 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 41 | &lt;geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 42 | &lt;body name="trunk" pos="0 0 0.7"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 43 | &lt;inertial pos="0.055138 -1.42184e-06 0.105043" quat="0.999959 1.39867e-05 -0.00902028 -1.39205e-05" mass="11.7016" diaginertia="0.0915734 0.0768118 0.0556067"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 44 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 45 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 46 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Trunk"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 47 | &lt;geom size="0.085 0.09 0.145" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 48 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 49 | &lt;body name="aahead_yaw_link" pos="0.0625 0 0.243"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 50 | &lt;inertial pos="-0.000508 -0.001403 0.057432" quat="0.763881 -0.0132172 0.00173419 0.645219" mass="0.44391" diaginertia="0.000241549 0.00022351 0.000149941"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 51 | &lt;joint name="aahead_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.309 1.309" armature="0.0018"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 52 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 53 | &lt;geom size="0.025 0.035" pos="0 0 0.06" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 54 | &lt;body name="aahead_pitch_link" pos="0 0 0.06185"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 55 | &lt;inertial pos="0.007802 0.001262 0.098631" quat="0.988453 0.106172 -0.0745686 -0.0782786" mass="0.631019" diaginertia="0.00203553 0.00192467 0.00172381"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 56 | &lt;joint name="aahead_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.35 0.96" armature="0.0018"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 57 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="H2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 58 | &lt;geom size="0.08" pos="0.01 0 0.11" rgba="0.4 0.4 0.4 0.5"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 59 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 60 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 61 | &lt;body name="left_shoulder_pitch_link" pos="0.0575 0.1063 0.219" quat="1 0 0.000440565 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 62 | &lt;inertial pos="-0.000677 0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 63 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 64 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AL1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 65 | &lt;geom size="0.03 0.035" pos="0 0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 66 | &lt;body name="left_shoulder_roll_link" pos="0 0.047 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 67 | &lt;inertial pos="0.003862 0.037976 0" quat="0.487991 0.511727 -0.487991 0.511727" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 68 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.623 1.736" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 69 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 70 | &lt;body name="left_elbow_pitch_link" pos="0.00025 0.0605 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 71 | &lt;inertial pos="0 0.085353 -9.9e-05" quat="0.70641 0.707803 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 72 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 73 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AL3"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 74 | &lt;geom size="0.03 0.095" pos="0 0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 75 | &lt;body name="left_elbow_yaw_link" pos="0 0.1471 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 76 | &lt;inertial pos="-0.000107344 0.11022 0.00058741" quat="0.707869 0.706344 -5.3547e-05 -0.000214933" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 77 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.077 1.658" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 78 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_hand_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 79 | &lt;geom size="0.029 0.065" pos="0 0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 80 | &lt;geom size="0.031" pos="0 0.216 0"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 81 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 82 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 83 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 84 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 85 | &lt;body name="right_shoulder_pitch_link" pos="0.0575 -0.1063 0.219" quat="1 0 0.000440565 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 86 | &lt;inertial pos="-0.000677 -0.044974 0" quat="0.50423 0.495734 -0.50423 0.495734" mass="0.53" diaginertia="0.001367 0.00129329 0.000292711"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 87 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.276 1.196" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 88 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="AR1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;geom size="0.03 0.035" pos="0 -0.047 0" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 90 | &lt;body name="right_shoulder_roll_link" pos="0 -0.047 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;inertial pos="0.003862 -0.037976 0" quat="0.511727 0.487991 -0.511727 0.487991" mass="0.16" diaginertia="0.000401 0.00034538 0.00017662"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 92 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.736 1.623" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 93 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR2"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 94 | &lt;body name="right_elbow_pitch_link" pos="0.00025 -0.0605 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 95 | &lt;inertial pos="0 -0.085353 -9.9e-05" quat="0.707803 0.70641 0 0" mass="1.02" diaginertia="0.012869 0.012798 0.000620953"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 96 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.235 2.235" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 97 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="AR3"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 98 | &lt;geom size="0.03 0.095" pos="0 -0.07 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;body name="right_elbow_yaw_link" pos="0 -0.1471 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 100 | &lt;inertial pos="-0.000107344 -0.11022 0.00058741" quat="0.706344 0.707869 0.000214933 5.3547e-05" mass="0.329214" diaginertia="0.00819152 0.00816355 0.000224963"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 101 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.658 2.077" armature="0.0282528"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 102 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_hand_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 103 | &lt;geom size="0.029 0.065" pos="0 -0.12 0" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 104 | &lt;geom size="0.031" pos="0 -0.216 0"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 105 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 106 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 107 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 108 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 109 | &lt;body name="waist_yaw_link" pos="0.0625 0 -0.1155"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;inertial pos="0.002284 3e-06 0.007301" quat="0.983649 0.000360386 -0.180076 0.00269791" mass="2.581" diaginertia="0.00536742 0.005299 0.00474258"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 111 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.012 1.012" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 112 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Waist"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 113 | &lt;geom size="0.06 0.05" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 114 | &lt;body name="left_hip_pitch_link" pos="0 0.106 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 116 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 117 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 118 | &lt;geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 119 | &lt;body name="left_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 120 | &lt;inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 121 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.363 1.536" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 122 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 123 | &lt;geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;body name="left_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 125 | &lt;inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 126 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 127 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 128 | &lt;geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 129 | &lt;body name="left_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 130 | &lt;inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 131 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 132 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 133 | &lt;geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 134 | &lt;body name="left_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 135 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 136 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" damping="0.2" armature="0"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 137 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Left"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 138 | &lt;body name="left_ankle_roll_link" pos="0 0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 139 | &lt;inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 140 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" damping="0.2" armature="0"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 141 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="left_foot_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 142 | &lt;geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 143 | &lt;site name="left_ankle_a_anchor" pos="-0.0415 0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 144 | &lt;site name="left_ankle_b_anchor" pos="-0.0415 -0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 145 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 146 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 147 | &lt;body name="left_ankle_drive_a_body" pos="-0.014 0.02775 -0.096"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 148 | &lt;inertial pos="0.021467968 0 0.00117318" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 149 | &lt;joint name="left_ankle_drive_a_joint" type="hinge" axis="0 1 0" range="-0.8187464729740654 1.0227913151109491" armature="0.0339552" damping="0.1"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 150 | &lt;geom type="capsule" fromto="0 0 0 0.04293593596233938 0 0.002346359528693609" size="0.008" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 151 | &lt;site name="left_ankle_drive_a_tip" pos="0.04293593596233938 0 0.002346359528693609" size="0.004" rgba="0.85 0.35 0.25 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 152 | &lt;body name="left_ankle_rod_a" pos="0.04293593596233938 0 0.002346359528693609"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 153 | &lt;inertial pos="-0.03521796798116969 -0.000125 -0.0828231797643468" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 154 | &lt;joint name="left_ankle_rod_a_ball" type="ball" damping="0.01" armature="0.001"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 155 | &lt;geom type="capsule" fromto="0 0 0 -0.07043593596233938 -0.0002500000000000002 -0.1656463595286936" size="0.005" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 156 | &lt;site name="left_ankle_rod_a_end" pos="-0.07043593596233938 -0.0002500000000000002 -0.1656463595286936" size="0.004" rgba="0.85 0.35 0.25 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 157 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 158 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 159 | &lt;body name="left_ankle_drive_b_body" pos="-0.014 -0.02775 -0.156"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 160 | &lt;inertial pos="0.021296689 0 -0.002949754" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 161 | &lt;joint name="left_ankle_drive_b_joint" type="hinge" axis="0 1 0" range="-0.6454320082084025 1.097331001571644" armature="0.0339552" damping="0.1"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 162 | &lt;geom type="capsule" fromto="0 0 0 0.04259337754140823 0 -0.0058995075739472075" size="0.008" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 163 | &lt;site name="left_ankle_drive_b_tip" pos="0.04259337754140823 0 -0.0058995075739472075" size="0.004" rgba="0.25 0.45 0.85 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 164 | &lt;body name="left_ankle_rod_b" pos="0.04259337754140823 0 -0.0058995075739472075"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 165 | &lt;inertial pos="-0.03504668877070412 0.000125 -0.0487002462130264" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 166 | &lt;joint name="left_ankle_rod_b_ball" type="ball" damping="0.01" armature="0.001"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 167 | &lt;geom type="capsule" fromto="0 0 0 -0.07009337754140824 0.0002500000000000002 -0.0974004924260528" size="0.005" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 168 | &lt;site name="left_ankle_rod_b_end" pos="-0.07009337754140824 0.0002500000000000002 -0.0974004924260528" size="0.004" rgba="0.25 0.45 0.85 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 169 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 170 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 171 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 172 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 173 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 175 | &lt;body name="right_hip_pitch_link" pos="0 -0.106 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 176 | &lt;inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 177 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.967 2.191" armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 178 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.76 0.76 0.76 1." mesh="Hip_Pitch_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 179 | &lt;geom size="0.045 0.0425" pos="-0.002 0 -0.02" quat="0.707105 0 0.707108 0" type="cylinder" rgba="0.76 0.76 0.76 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 180 | &lt;body name="right_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 181 | &lt;inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 182 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.536 0.363" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 183 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Roll_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 184 | &lt;geom size="0.045 0.04" pos="0 0 -0.11" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 185 | &lt;body name="right_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 186 | &lt;inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 187 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.076 1.062" armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 188 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Hip_Yaw_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 189 | &lt;geom size="0.055 0.045" pos="-0.015 0 -0.135" quat="0.707105 0.707108 0 0" type="cylinder" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 190 | &lt;body name="right_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 191 | &lt;inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 192 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0 2.145" armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 193 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Shank_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 194 | &lt;geom size="0.05 0.04 0.07" pos="0 0 -0.15" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 195 | &lt;body name="right_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 196 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 197 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.87 0.35" damping="0.2" armature="0"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 198 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="Ankle_Cross_Right"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 199 | &lt;body name="right_ankle_roll_link" pos="0 -0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 200 | &lt;inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 201 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.44 0.44" damping="0.2" armature="0"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 202 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.4 0.4 0.4 1." mesh="right_foot_link"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 203 | &lt;geom size="0.112434 0.05 0.02183" pos="0.0101079 0 -0.0214208" type="box" rgba="0.4 0.4 0.4 0."/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 204 | &lt;site name="right_ankle_a_anchor" pos="-0.0415 -0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 205 | &lt;site name="right_ankle_b_anchor" pos="-0.0415 0.0275 0.0327" size="0.004" rgba="0.1 0.8 0.1 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 206 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 207 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 208 | &lt;body name="right_ankle_drive_a_body" pos="-0.014 -0.02775 -0.096"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 209 | &lt;inertial pos="0.021467968 0 0.00117318" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 210 | &lt;joint name="right_ankle_drive_a_joint" type="hinge" axis="0 1 0" range="-0.8187464729740654 1.0227913151109491" armature="0.0339552" damping="0.1"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 211 | &lt;geom type="capsule" fromto="0 0 0 0.04293593596233938 0 0.002346359528693609" size="0.008" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 212 | &lt;site name="right_ankle_drive_a_tip" pos="0.04293593596233938 0 0.002346359528693609" size="0.004" rgba="0.85 0.35 0.25 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 213 | &lt;body name="right_ankle_rod_a" pos="0.04293593596233938 0 0.002346359528693609"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 214 | &lt;inertial pos="-0.03521796798116969 0.000125 -0.0828231797643468" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 215 | &lt;joint name="right_ankle_rod_a_ball" type="ball" damping="0.01" armature="0.001"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 216 | &lt;geom type="capsule" fromto="0 0 0 -0.07043593596233938 0.0002500000000000002 -0.1656463595286936" size="0.005" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 217 | &lt;site name="right_ankle_rod_a_end" pos="-0.07043593596233938 0.0002500000000000002 -0.1656463595286936" size="0.004" rgba="0.85 0.35 0.25 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 218 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 219 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 220 | &lt;body name="right_ankle_drive_b_body" pos="-0.014 0.02775 -0.156"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 221 | &lt;inertial pos="0.021296689 0 -0.002949754" mass="0.03" diaginertia="2e-05 2e-05 2e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 222 | &lt;joint name="right_ankle_drive_b_joint" type="hinge" axis="0 1 0" range="-0.6454320082084025 1.097331001571644" armature="0.0339552" damping="0.1"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 223 | &lt;geom type="capsule" fromto="0 0 0 0.04259337754140823 0 -0.0058995075739472075" size="0.008" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 224 | &lt;site name="right_ankle_drive_b_tip" pos="0.04259337754140823 0 -0.0058995075739472075" size="0.004" rgba="0.25 0.45 0.85 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 225 | &lt;body name="right_ankle_rod_b" pos="0.04259337754140823 0 -0.0058995075739472075"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 226 | &lt;inertial pos="-0.03504668877070412 -0.000125 -0.0487002462130264" mass="0.02" diaginertia="1e-05 1e-05 1e-05"/&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 227 | &lt;joint name="right_ankle_rod_b_ball" type="ball" damping="0.01" armature="0.001"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 228 | &lt;geom type="capsule" fromto="0 0 0 -0.07009337754140824 -0.0002500000000000002 -0.0974004924260528" size="0.005" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 229 | &lt;site name="right_ankle_rod_b_end" pos="-0.07009337754140824 -0.0002500000000000002 -0.0974004924260528" size="0.004" rgba="0.25 0.45 0.85 1"/&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 230 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 231 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 232 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 233 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 234 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 235 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 236 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 237 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 238 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 239 | &lt;equality&gt; | Markup element | Defines or closes the equality element. | Parsed by the owning manifest, model or markup loader. | equality |
| 240 | &lt;connect name="left_ankle_a_loop" site1="left_ankle_rod_a_end" site2="left_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 241 | &lt;connect name="left_ankle_b_loop" site1="left_ankle_rod_b_end" site2="left_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 242 | &lt;connect name="right_ankle_a_loop" site1="right_ankle_rod_a_end" site2="right_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 243 | &lt;connect name="right_ankle_b_loop" site1="right_ankle_rod_b_end" site2="right_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001"/&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 244 | &lt;/equality&gt; | Markup element | Defines or closes the equality element. | Parsed by the owning manifest, model or markup loader. | equality |
| 245 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 246 | &lt;motor name="aahead_yaw_joint" joint="aahead_yaw_joint" forcerange="-7.0 7.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 247 | &lt;motor name="aahead_pitch_joint" joint="aahead_pitch_joint" forcerange="-7.0 7.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 248 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 249 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 250 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 251 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 252 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 253 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 254 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 255 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" forcerange="-38.3 38.3"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 256 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 257 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 258 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 259 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 260 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 261 | &lt;motor name="left_ankle_drive_a_joint" joint="left_ankle_drive_a_joint" forcerange="-43 43"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 262 | &lt;motor name="left_ankle_drive_b_joint" joint="left_ankle_drive_b_joint" forcerange="-43 43"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 263 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 264 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 265 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 266 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 267 | &lt;motor name="right_ankle_drive_a_joint" joint="right_ankle_drive_a_joint" forcerange="-43 43"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 268 | &lt;motor name="right_ankle_drive_b_joint" joint="right_ankle_drive_b_joint" forcerange="-43 43"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 269 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 270 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 271 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 272 | &lt;gyro name="angular-velocity" site="imu" noise="0.005" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 273 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 274 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

