# Source atlas · Part 27

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_026.md) · [Next part](part_028.md)

<a id="f-c3007bd1d0bf6f"></a>

#### 10.214 Booster_T2/assets/booster_assets/robots/T1/T1_29dof.urdf

- Package and format — · xml · mode depends on caller. 1668 lines.
- Role T1 29dof — Robot descriptions, meshes and simulation assets.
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
    6    name="T1_7dof">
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
  352          xyz="-0.00046851 0.062372 0.0015178"
  353          rpy="0 0 0" />
  354        <mass
  355          value="0.5570" />
  356        <inertia
  357          ixx="0.001673"
  358          ixy="-1.2E-05"
  359          ixz="0"
  360          iyy="0.000214"
  361          iyz="4E-06"
  362          izz="0.001608" />
  363      </inertial>
  364      <collision>
  365        <origin
  366          xyz="0 0.08 0"
  367          rpy="1.5708 0 0" />
  368        <geometry>
  369          <cylinder radius="0.04" length="0.14" />
  370        </geometry>
  371      </collision>
  372      <visual>
  373        <origin
  374          xyz="0 0 0"
  375          rpy="0 0 0" />
  376        <geometry>
  377          <mesh
  378            filename="meshes/AL4.STL" />
  379        </geometry>
  380        <material
  381          name="">
  382          <color
  383            rgba="0.4 0.4 0.4 0.3" />
  384        </material>
  385      </visual>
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
  406      name="left_wrist_pitch_link">
  407      <inertial>
  408        <origin
  409          xyz="-3.8402E-05 0.036076 0.0056711"
  410          rpy="0 0 0" />
  411        <mass
  412          value="0.43402" />
  413        <inertia
  414          ixx="0.000823"
  415          ixy="0"
  416          ixz="0"
  417          iyy="0.000216"
  418          iyz="9.8E-05"
  419          izz="0.000785" />
  420      </inertial>
  421      <visual>
  422        <origin
  423          xyz="0 0 0"
  424          rpy="0 0 0" />
  425        <geometry>
  426          <mesh
  427            filename="meshes/AL5.STL" />
  428        </geometry>
  429        <material
  430          name="">
  431          <color
  432            rgba="0.4 0.4 0.4 0.3" />
  433        </material>
  434      </visual>
  435    </link>
  436    <joint
  437      name="left_wrist_pitch_joint"
  438      type="revolute">
  439      <origin
  440        xyz="0 0.105 0.00025"
  441        rpy="0 0 0" />
  442      <parent
  443        link="left_elbow_yaw_link" />
  444      <child
  445        link="left_wrist_pitch_link" />
  446      <axis
  447        xyz="0 1 0" />
  448      <limit
  449        lower="-2.5821"
  450        upper="2.5821"
  451        effort="7"
  452        velocity="41.89" />
  453    </joint>
  454    <link
  455      name="left_wrist_yaw_link">
  456      <inertial>
  457        <origin
  458          xyz="-0.00072939 0.056578 -0.0056257"
  459          rpy="0 0 0" />
  460        <mass
  461          value="0.47922" />
  462        <inertia
  463          ixx="0.001171"
  464          ixy="-1.5E-05"
  465          ixz="-1E-06"
  466          iyy="0.000166"
  467          iyz="-1.5E-05"
  468          izz="0.001138" />
  469      </inertial>
  470      <visual>
  471        <origin
  472          xyz="0 0 0"
  473          rpy="0 0 0" />
  474        <geometry>
  475          <mesh
  476            filename="meshes/AL6.STL" />
  477        </geometry>
  478        <material
  479          name="">
  480          <color
  481            rgba="0.4 0.4 0.4 0.3" />
  482        </material>
  483      </visual>
  484    </link>
  485    <joint
  486      name="left_wrist_yaw_joint"
  487      type="revolute">
  488      <origin
  489        xyz="0 0.042 0"
  490        rpy="0 0 0" />
  491      <parent
  492        link="left_wrist_pitch_link" />
  493      <child
  494        link="left_wrist_yaw_link" />
  495      <axis
  496        xyz="0 0 1" />
  497      <limit
  498        lower="-1.8185"
  499        upper="1.4261"
  500        effort="38.3"
  501        velocity="17.59" />
  502    </joint>
  503    <link
  504      name="left_wrist_roll_link">
  505      <inertial>
  506        <origin
  507          xyz="-0.0067917 0.06373 0.011867"
  508          rpy="0 0 0" />
  509        <mass
  510          value="0.30603" />
  511        <inertia
  512          ixx="0.002302"
  513          ixy="0.000002"
  514          ixz="0.000000"
  515          iyy="0.000307"
  516          iyz="-0.000108"
  517          izz="0.002439" />
  518      </inertial>
  519      <collision>
  520        <origin
  521          xyz="0 0.1 0"
  522          rpy="1.5708 0 0" />
  523        <geometry>
  524          <cylinder radius="0.06" length="0.15" />
  525        </geometry>
  526      </collision>
  527      <visual>
  528        <origin
  529          xyz="0 0 0"
  530          rpy="0 0 0" />
  531        <geometry>
  532          <mesh
  533            filename="meshes/AL7.STL" />
  534        </geometry>
  535        <material
  536          name="">
  537          <color
  538            rgba="0.4 0.4 0.4 0.3" />
  539        </material>
  540      </visual>
  541    </link>
  542    <joint
  543      name="left_wrist_roll_joint"
  544      type="revolute">
  545      <origin
  546        xyz="0.00475 0.07 0.0015"
  547        rpy="0 0 0" />
  548      <parent
  549        link="left_wrist_yaw_link" />
  550      <child
  551        link="left_wrist_roll_link" />
  552      <axis
  553        xyz="1 0 0" />
  554      <limit
  555        lower="-0.758"
  556        upper="1.4285"
  557        effort="7"
  558        velocity="41.89" />
  559    </joint>
  560    <link
  561      name="right_shoulder_pitch_link">
  562      <inertial>
  563        <origin
  564          xyz="-0.000677 -0.044974 0.000000"
  565          rpy="0 0 0" />
  566        <mass
  567          value="0.53" />
  568        <inertia
  569          ixx="0.001293"
  570          ixy="-0.000017"
  571          ixz="0.000000"
  572          iyy="0.000293"
  573          iyz="0.000000"
  574          izz="0.001367" />
  575      </inertial>
  576      <visual>
  577        <origin
  578          xyz="0 0 0"
  579          rpy="0 0 0" />
  580        <geometry>
  581          <mesh
  582            filename="meshes/AR1.STL" />
  583        </geometry>
  584        <material
  585          name="">
  586          <color
  587            rgba="0.76 0.76 0.76 0.2" />
  588        </material>
  589      </visual>
  590      <collision>
  591        <origin
  592          xyz="0 -0.047 0"
  593          rpy="0 1.5708 0" />
  594        <geometry>
  595          <cylinder radius="0.03" length="0.07" />
  596        </geometry>
  597      </collision>
  598    </link>
  599    <joint
  600      name="right_shoulder_pitch_joint"
  601      type="revolute">
  602      <origin
  603        xyz="0.0575 -0.1063 0.219"
  604        rpy="0 0.00088113 0" />
  605      <parent
  606        link="trunk" />
  607      <child
  608        link="right_shoulder_pitch_link" />
  609      <axis
  610        xyz="0 1 0" />
  611      <limit
  612        lower="-3.276"
  613        upper="1.196"
  614        effort="38.3"
  615        velocity="17.59" />
  616    </joint>
  617    <link
  618      name="right_shoulder_roll_link">
  619      <inertial>
  620        <origin
  621          xyz="0.003862 -0.037976 0.000000"
  622          rpy="0 0 0" />
  623        <mass
  624          value="0.160" />
  625        <inertia
  626          ixx="0.000345"
  627          ixy="-0.000008"
  628          ixz="0.000000"
  629          iyy="0.000177"
  630          iyz="0.000000"
  631          izz="0.000401" />
  632      </inertial>
  633      <visual>
  634        <origin
  635          xyz="0 0 0"
  636          rpy="0 0 0" />
  637        <geometry>
  638          <mesh
  639            filename="meshes/AR2.STL" />
  640        </geometry>
  641        <material
  642          name="">
  643          <color
  644            rgba="0.4 0.4 0.4 0.3" />
  645        </material>
  646      </visual>
  647    </link>
  648    <joint
  649      name="right_shoulder_roll_joint"
  650      type="revolute">
  651      <origin
  652        xyz="0 -0.047 0"
  653        rpy="0 0 0" />
  654      <parent
  655        link="right_shoulder_pitch_link" />
  656      <child
  657        link="right_shoulder_roll_link" />
  658      <axis
  659        xyz="1 0 0" />
  660      <limit
  661        lower="-1.736"
  662        upper="1.623"
  663        effort="38.3"
  664        velocity="17.59" />
  665    </joint>
  666    <link
  667      name="right_elbow_pitch_link">
  668      <inertial>
  669        <origin  
  670          xyz="0.000000 -0.085353 -0.000099"
  671          rpy="0 0 0" />
  672        <mass
  673          value="1.02" />
  674        <inertia
  675          ixx="0.012869"
  676          ixy="0.000000"
  677          ixz="0.000000"
  678          iyy="0.000621"
  679          iyz="0.000024"
  680          izz="0.012798" />
  681      </inertial>
  682      <visual>
  683        <origin
  684          xyz="0 0 0"
  685          rpy="0 0 0" />
  686        <geometry>
  687          <mesh
  688            filename="meshes/AR3.STL" />
  689        </geometry>
  690        <material
  691          name="">
  692          <color
  693            rgba="0.4 0.4 0.4 0.3" />
  694        </material>
  695      </visual>
  696      <collision>
  697        <origin
  698          xyz="0 -0.07 0"
  699          rpy="1.5708 0 0" />
  700        <geometry>
  701          <cylinder radius="0.03" length="0.19" />
  702        </geometry>
  703      </collision>
  704    </link>
  705    <joint
  706      name="right_elbow_pitch_joint"
  707      type="revolute">
  708      <origin
  709        xyz="0.00025 -0.0605 0"
  710        rpy="0 0 0" />
  711      <parent
  712        link="right_shoulder_roll_link" />
  713      <child
  714        link="right_elbow_pitch_link" />
  715      <axis
  716        xyz="0 1 0" />
  717      <limit
  718        lower="-2.235"
  719        upper="2.235"
  720        effort="38.3"
  721        velocity="17.59" />
  722    </joint>
  723    <link
  724      name="right_elbow_yaw_link">
  725      <inertial>
  726        <origin
  727          xyz="-0.0004573 -0.067734 0.0017465"
  728          rpy="0 0 0" />
  729        <mass
  730          value="0.5570" />
  731        <inertia
  732          ixx="0.002292"
  733          ixy="1.4E-05"
  734          ixz="0"
  735          iyy="0.000234"
  736          iyz="-5E-06"
  737          izz="0.002223" />
  738      </inertial>
  739      <collision>
  740        <origin
  741          xyz="0 -0.08 0"
  742          rpy="1.5708 0 0" />
  743        <geometry>
  744          <cylinder radius="0.04" length="0.14" />
  745        </geometry>
  746      </collision>
  747      <visual>
  748        <origin
  749          xyz="0 0 0"
  750          rpy="0 0 0" />
  751        <geometry>
  752          <mesh
  753            filename="meshes/AR4.STL" />
  754        </geometry>
  755        <material
  756          name="">
  757          <color
  758            rgba="0.4 0.4 0.4 0.3" />
  759        </material>
  760      </visual>
  761    </link>
  762    <joint
  763      name="right_elbow_yaw_joint"
  764      type="revolute">
  765      <origin
  766        xyz="0 -0.1471 0"
  767        rpy="0 0 0" />
  768      <parent
  769        link="right_elbow_pitch_link" />
  770      <child
  771        link="right_elbow_yaw_link" />
  772      <axis
  773        xyz="0 0 1" />
  774      <limit
  775        lower="-1.658"
  776        upper="2.077"
  777        effort="38.3"
  778        velocity="17.59" />
  779    </joint>
  780    <link
  781      name="right_wrist_pitch_link">
  782      <inertial>
  783        <origin
  784          xyz="3.7355E-05 -0.035638 0.0053147"
  785          rpy="0 0 0" />
  786        <mass
  787          value="0.43402" />
  788        <inertia
  789          ixx="0.000836"
  790          ixy="0"
  791          ixz="0"
  792          iyy="0.00022"
  793          iyz="-9.5E-05"
  794          izz="0.000797" />
  795      </inertial>
  796      <visual>
  797        <origin
  798          xyz="0 0 0"
  799          rpy="0 0 0" />
  800        <geometry>
  801          <mesh
  802            filename="meshes/AR5.STL" />
  803        </geometry>
  804        <material
  805          name="">
  806          <color
  807            rgba="0.4 0.4 0.4 0.3" />
  808        </material>
  809      </visual>
  810    </link>
  811    <joint
  812      name="right_wrist_pitch_joint"
  813      type="revolute">
  814      <origin
  815        xyz="0 -0.105 0.00025"
  816        rpy="0 0 0" />
  817      <parent
  818        link="right_elbow_yaw_link" />
  819      <child
  820        link="right_wrist_pitch_link" />
  821      <axis
  822        xyz="0 1 0" />
  823      <limit
  824        lower="-2.5821"
  825        upper="2.5821"
  826        effort="7"
  827        velocity="41.89" />
  828    </joint>
  829    <link
  830      name="right_wrist_yaw_link">
  831      <inertial>
  832        <origin
  833          xyz="-0.0011437 -0.056205 -0.0056621"
  834          rpy="0 0 0" />
  835        <mass
  836          value="0.47922" />
  837        <inertia
  838          ixx="0.001238"
  839          ixy="2.4E-05"
  840          ixz="-1E-06"
  841          iyy="0.000182"
  842          iyz="1.4E-05"
  843          izz="0.00121" />
  844      </inertial>
  845      <visual>
  846        <origin
  847          xyz="0 0 0"
  848          rpy="0 0 0" />
  849        <geometry>
  850          <mesh
  851            filename="meshes/AR6.STL" />
  852        </geometry>
  853        <material
  854          name="">
  855          <color
  856            rgba="0.4 0.4 0.4 0.3" />
  857        </material>
  858      </visual>
  859    </link>
  860    <joint
  861      name="right_wrist_yaw_joint"
  862      type="revolute">
  863      <origin
  864        xyz="0 -0.042 0"
  865        rpy="0 0 0" />
  866      <parent
  867        link="right_wrist_pitch_link" />
  868      <child
  869        link="right_wrist_yaw_link" />
  870      <axis
  871        xyz="0 0 1" />
  872      <limit
  873        lower="-1.4261"
  874        upper="1.8185"
  875        effort="38.3"
  876        velocity="17.59" />
  877    </joint>
  878    <link
  879      name="right_wrist_roll_link">
  880      <inertial>
  881        <origin
  882          xyz="-0.0047758 -0.064411 0.011992"
  883          rpy="0 0 0" />
  884        <mass
  885          value="0.30603" />
  886        <inertia
  887          ixx="0.002287"
  888          ixy="-0.000002"
  889          ixz="0.000000"
  890          iyy="0.000292"
  891          iyz="-0.000102"
  892          izz="0.002418" />
  893      </inertial>
  894      <collision>
  895        <origin
  896          xyz="0 -0.1 0"
  897          rpy="1.5708 0 0" />
  898        <geometry>
  899          <cylinder radius="0.06" length="0.15" />
  900        </geometry>
  901      </collision>
  902      <visual>
  903        <origin
  904          xyz="0 0 0"
  905          rpy="0 0 0" />
  906        <geometry>
  907          <mesh
  908            filename="meshes/AR7.STL" />
  909        </geometry>
  910        <material
  911          name="">
  912          <color
  913            rgba="0.4 0.4 0.4 0.3" />
  914        </material>
  915      </visual>
  916    </link>
  917    <joint
  918      name="right_wrist_roll_joint"
  919      type="revolute">
  920      <origin
  921        xyz="0.00475 -0.07 0.0015"
  922        rpy="0 0 0" />
  923      <parent
  924        link="right_wrist_yaw_link" />
  925      <child
  926        link="right_wrist_roll_link" />
  927      <axis
  928        xyz="1 0 0" />
  929      <limit
  930        lower="-1.4285"
  931        upper="0.758"
  932        effort="7"
  933        velocity="41.89" />
  934    </joint>
  935  
  936    <link
  937      name="waist_yaw_link">
  938      <inertial>
  939        <origin
  940          xyz="0.002284 0.000003 0.007301"
  941          rpy="0 0 0" />
  942        <mass
  943          value="2.581" />
  944        <inertia
  945          ixx="0.005289"
  946          ixy="0.000000"
  947          ixz="0.000207"
  948          iyy="0.005299"
  949          iyz="0.000001"
  950          izz="0.004821" />
  951      </inertial>
  952      <visual>
  953        <origin
  954          xyz="0 0 0"
  955          rpy="0 0 0" />
  956        <geometry>
  957          <mesh
  958            filename="meshes/Waist.STL" />
  959        </geometry>
  960        <material
  961          name="">
  962          <color
  963            rgba="0.4 0.4 0.4 0.3" />
  964        </material>
  965      </visual>
  966      <collision>
  967        <origin
  968          xyz="0 0 0"
  969          rpy="1.5708 0 0" />
  970        <geometry>
  971          <cylinder radius="0.06" length="0.1" />
  972        </geometry>
  973      </collision>
  974    </link>
  975    <joint
  976      name="waist_yaw_joint"
  977      type="revolute">
  978      <origin
  979        xyz="0.0625 0 -0.1155"
  980        rpy="0 0 0" />
  981      <parent
  982        link="trunk" />
  983      <child
  984        link="waist_yaw_link" />
  985      <axis
  986        xyz="0 0 1" />
  987      <limit
  988        lower="-1.012"
  989        upper="1.012"
  990        effort="68.0"
  991        velocity="14.66" />
  992    </joint>
  993    <link
  994      name="left_hip_pitch_link">
  995      <inertial>
  996        <origin
  997          xyz="0.000534 -0.007296 -0.018083"
  998          rpy="0 0 0" />
  999        <mass
 1000          value="1.021" />
 1001        <inertia
 1002          ixx="0.001805"
 1003          ixy="0.000006"
 1004          ixz="-0.000015"
 1005          iyy="0.001421"
 1006          iyz="0.000080"
 1007          izz="0.001292" />
 1008      </inertial>
 1009      <visual>
 1010        <origin
 1011          xyz="0 0 0"
 1012          rpy="0 0 0" />
 1013        <geometry>
 1014          <mesh
 1015            filename="meshes/Hip_Pitch_Left.STL" />
 1016        </geometry>
 1017        <material
 1018          name="">
 1019          <color
 1020            rgba="0.76 0.76 0.76 0.2" />
 1021        </material>
 1022      </visual>
 1023      <collision>
 1024        <origin
 1025          xyz="-0.002 0 -0.02"
 1026          rpy="0 1.5708 0" />
 1027        <geometry>
 1028          <cylinder radius="0.045" length="0.085" />
 1029        </geometry>
 1030      </collision>
 1031    </link>
 1032    <joint
 1033      name="left_hip_pitch_joint"
 1034      type="revolute">
 1035      <origin
 1036        xyz="0 0.106 0"
 1037        rpy="0 0 0" />
 1038      <parent
 1039        link="waist_yaw_link" />
 1040      <child
 1041        link="left_hip_pitch_link" />
 1042      <axis
 1043        xyz="0 1 0" />
 1044      <limit
 1045        lower="-2.967"
 1046        upper="2.191"
 1047        effort="98.8"
 1048        velocity="15.29" />
 1049    </joint>
 1050    <link
 1051      name="left_hip_roll_link">
 1052      <inertial>
 1053        <origin
 1054          xyz="0.001101 0.000024 -0.053750"
 1055          rpy="0 0 0" />
 1056        <mass
 1057          value="0.385" />
 1058        <inertia
 1059          ixx="0.001517"
 1060          ixy="0.000000"
 1061          ixz="0.000017"
 1062          iyy="0.001743"
 1063          iyz="0.000000"
 1064          izz="0.000515" />
 1065      </inertial>
 1066      <visual>
 1067        <origin
 1068          xyz="0 0 0"
 1069          rpy="0 0 0" />
 1070        <geometry>
 1071          <mesh
 1072            filename="meshes/Hip_Roll_Left.STL" />
 1073        </geometry>
 1074        <material
 1075          name="">
 1076          <color
 1077            rgba="0.4 0.4 0.4 0.3" />
 1078        </material>
 1079      </visual>
 1080      <collision>
 1081        <origin
 1082          xyz="0 0 -0.11"
 1083          rpy="0 0 0" />
 1084        <geometry>
 1085          <cylinder radius="0.045" length="0.08" />
 1086        </geometry>
 1087      </collision>
 1088    </link>
 1089    <joint
 1090      name="left_hip_roll_joint"
 1091      type="revolute">
 1092      <origin
 1093        xyz="0 0 -0.02"
 1094        rpy="0 0 0" />
 1095      <parent
 1096        link="left_hip_pitch_link" />
 1097      <child
 1098        link="left_hip_roll_link" />
 1099      <axis
 1100        xyz="1 0 0" />
 1101      <limit
 1102        lower="-0.363"
 1103        upper="1.536"
 1104        effort="68.0"
 1105        velocity="14.66" />
 1106    </joint>
 1107    <link
 1108      name="left_hip_yaw_link">
 1109      <inertial>
 1110        <origin
 1111          xyz="-0.007233 0.000206 -0.089184"
 1112          rpy="0 0 0" />
 1113        <mass
 1114          value="2.166" />
 1115        <inertia
 1116          ixx="0.025108"
 1117          ixy="-0.000007"
 1118          ixz="0.002094"
 1119          iyy="0.025733"
 1120          iyz="-0.000050"
 1121          izz="0.002787" />
 1122      </inertial>
 1123      <visual>
 1124        <origin
 1125          xyz="0 0 0"
 1126          rpy="0 0 0" />
 1127        <geometry>
 1128          <mesh
 1129            filename="meshes/Hip_Yaw_Left.STL" />
 1130        </geometry>
 1131        <material
 1132          name="">
 1133          <color
 1134            rgba="0.4 0.4 0.4 0.3" />
 1135        </material>
 1136      </visual>
 1137      <collision>
 1138        <origin
 1139          xyz="-0.015 0 -0.135"
 1140          rpy="1.5708 0 0" />
 1141        <geometry>
 1142          <cylinder radius="0.055" length="0.09" />
 1143        </geometry>
 1144      </collision>
 1145    </link>
 1146    <joint
 1147      name="left_hip_yaw_joint"
 1148      type="revolute">
 1149      <origin
 1150        xyz="0 0 -0.081854"
 1151        rpy="0 0 0" />
 1152      <parent
 1153        link="left_hip_roll_link" />
 1154      <child
 1155        link="left_hip_yaw_link" />
 1156      <axis
 1157        xyz="0 0 1" />
 1158      <limit
 1159        lower="-1.076"
 1160        upper="1.062"
 1161        effort="68.0"
 1162        velocity="14.66" />
 1163    </joint>
 1164    <link
 1165      name="left_knee_pitch_link">
 1166      <inertial>
 1167        <origin
 1168          xyz="-0.006012 0.000259 -0.124318"
 1169          rpy="0 0 0" />
 1170        <mass
 1171          value="1.82" />
 1172        <inertia
 1173          ixx="0.034618"
 1174          ixy="0.000011"
 1175          ixz="0.001561"
 1176          iyy="0.034539"
 1177          iyz="0.000197"
 1178          izz="0.001934" />
 1179      </inertial>
 1180      <visual>
 1181        <origin
 1182          xyz="0 0 0"
 1183          rpy="0 0 0" />
 1184        <geometry>
 1185          <mesh
 1186            filename="meshes/Shank_Left.STL" />
 1187        </geometry>
 1188        <material
 1189          name="">
 1190          <color
 1191            rgba="0.4 0.4 0.4 0.3" />
 1192        </material>
 1193      </visual>
 1194      <collision>
 1195        <origin
 1196          xyz="0 0 -0.15"
 1197          rpy="0 0 0" />
 1198        <geometry>
 1199          <box size="0.1 0.08 0.14" />
 1200        </geometry>
 1201      </collision>
 1202    </link>
 1203    <joint
 1204      name="left_knee_pitch_joint"
 1205      type="revolute">
 1206      <origin
 1207        xyz="-0.014 0 -0.134"
 1208        rpy="0 0 0" />
 1209      <parent
 1210        link="left_hip_yaw_link" />
 1211      <child
 1212        link="left_knee_pitch_link" />
 1213      <axis
 1214        xyz="0 1 0" />
 1215      <limit
 1216        lower="0"
 1217        upper="2.145"
 1218        effort="130.5"
 1219        velocity="14.76" />
 1220    </joint>
 1221    <link
 1222      name="left_ankle_pitch_link">
 1223      <inertial>
 1224        <origin
 1225          xyz="-0.003722 0.000000 -0.007981"
 1226          rpy="0 0 0" />
 1227        <mass
 1228          value="0.073" />
 1229        <inertia
 1230          ixx="0.000012"
 1231          ixy="0.000000"
 1232          ixz="0.000003"
 1233          iyy="0.000029"
 1234          iyz="0.000000"
 1235          izz="0.000025" />
 1236      </inertial>
 1237      <visual>
 1238        <origin
 1239          xyz="0 0 0"
 1240          rpy="0 0 0" />
 1241        <geometry>
 1242          <mesh
 1243            filename="meshes/Ankle_Cross_Left.STL" />
 1244        </geometry>
 1245        <material
 1246          name="">
 1247          <color
 1248            rgba="0.4 0.4 0.4 0.3" />
 1249        </material>
 1250      </visual>
 1251    </link>
 1252    <joint
 1253      name="left_ankle_pitch_joint"
 1254      type="revolute">
 1255      <origin
 1256        xyz="0 0 -0.28"
 1257        rpy="0 0 0" />
 1258      <parent
 1259        link="left_knee_pitch_link" />
 1260      <child
 1261        link="left_ankle_pitch_link" />
 1262      <axis
 1263        xyz="0 1 0" />
 1264      <limit
 1265        lower="-0.87"
 1266        upper="0.35"
 1267        effort="73.1"
 1268        velocity="12.57" />
 1269    </joint>
 1270    <link
 1271      name="left_ankle_roll_link">
 1272      <inertial>
 1273        <origin
 1274          xyz="-0.000249 0.000000 -0.009140"
 1275          rpy="0 0 0" />
 1276        <mass
 1277          value="0.685" />
 1278        <inertia
 1279          ixx="0.001738"
 1280          ixy="0.000000"
 1281          ixz="-0.000147"
 1282          iyy="0.002385"
 1283          iyz="0.000000"
 1284          izz="0.002671" />
 1285      </inertial>
 1286      <visual>
 1287        <origin
 1288          xyz="0 0 0"
 1289          rpy="0 0 0" />
 1290        <geometry>
 1291          <mesh
 1292            filename="meshes/left_foot_link.STL" />
 1293        </geometry>
 1294        <material
 1295          name="">
 1296          <color
 1297            rgba="0.4 0.4 0.4 0.3" />
 1298        </material>
 1299      </visual>
 1300      <collision>
 1301        <origin
 1302          xyz="0.0101079 0 -0.0214208"
 1303          rpy="0 0 0" />
 1304        <geometry>
 1305          <box size="0.224868 0.1 0.04366" />
 1306        </geometry>
 1307      </collision>
 1308    </link>
 1309    <joint
 1310      name="left_ankle_roll_joint"
 1311      type="revolute">
 1312      <origin
 1313        xyz="0 0.00025 -0.012"
 1314        rpy="0 0 0" />
 1315      <parent
 1316        link="left_ankle_pitch_link" />
 1317      <child
 1318        link="left_ankle_roll_link" />
 1319      <axis
 1320        xyz="1 0 0" />
 1321      <limit
 1322        lower="-0.44"
 1323        upper="0.44"
 1324        effort="17.2"
 1325        velocity="12.57" />
 1326    </joint>
 1327    <link
 1328      name="right_hip_pitch_link">
 1329      <inertial>
 1330        <origin
 1331          xyz="0.000534 0.007514 -0.018082"
 1332          rpy="0 0 0" />
 1333        <mass
 1334          value="1.021" />
 1335        <inertia
 1336          ixx="0.001805"
 1337          ixy="-0.000008"
 1338          ixz="-0.000015"
 1339          iyy="0.001421"
 1340          iyz="-0.000085"
 1341          izz="0.001292" />
 1342      </inertial>
 1343      <visual>
 1344        <origin
 1345          xyz="0 0 0"
 1346          rpy="0 0 0" />
 1347        <geometry>
 1348          <mesh
 1349            filename="meshes/Hip_Pitch_Right.STL" />
 1350        </geometry>
 1351        <material
 1352          name="">
 1353          <color
 1354            rgba="0.76 0.76 0.76 0.2" />
 1355        </material>
 1356      </visual>
 1357      <collision>
 1358        <origin
 1359          xyz="-0.002 0 -0.02"
 1360          rpy="0 1.5708 0" />
 1361        <geometry>
 1362          <cylinder radius="0.045" length="0.085" />
 1363        </geometry>
 1364      </collision>
 1365    </link>
 1366    <joint
 1367      name="right_hip_pitch_joint"
 1368      type="revolute">
 1369      <origin
 1370        xyz="0 -0.106 0"
 1371        rpy="0 0 0" />
 1372      <parent
 1373        link="waist_yaw_link" />
 1374      <child
 1375        link="right_hip_pitch_link" />
 1376      <axis
 1377        xyz="0 1 0" />
 1378      <limit
 1379        lower="-2.967"
 1380        upper="2.191"
 1381        effort="98.8"
 1382        velocity="15.29" />
 1383    </joint>
 1384    <link
 1385      name="right_hip_roll_link">
 1386      <inertial>
 1387        <origin
 1388          xyz="0.001099 0.000024 -0.053748"
 1389          rpy="0 0 0" />
 1390        <mass
 1391          value="0.385" />
 1392        <inertia
 1393          ixx="0.001517"
 1394          ixy="0.000000"
 1395          ixz="0.000017"
 1396          iyy="0.001743"
 1397          iyz="0.000000"
 1398          izz="0.000515" />
 1399      </inertial>
 1400      <visual>
 1401        <origin
 1402          xyz="0 0 0"
 1403          rpy="0 0 0" />
 1404        <geometry>
 1405          <mesh
 1406            filename="meshes/Hip_Roll_Right.STL" />
 1407        </geometry>
 1408        <material
 1409          name="">
 1410          <color
 1411            rgba="0.4 0.4 0.4 0.3" />
 1412        </material>
 1413      </visual>
 1414      <collision>
 1415        <origin
 1416          xyz="0 0 -0.11"
 1417          rpy="0 0 0" />
 1418        <geometry>
 1419          <cylinder radius="0.045" length="0.08" />
 1420        </geometry>
 1421      </collision>
 1422    </link>
 1423    <joint
 1424      name="right_hip_roll_joint"
 1425      type="revolute">
 1426      <origin
 1427        xyz="0 0 -0.02"
 1428        rpy="0 0 0" />
 1429      <parent
 1430        link="right_hip_pitch_link" />
 1431      <child
 1432        link="right_hip_roll_link" />
 1433      <axis
 1434        xyz="1 0 0" />
 1435      <limit
 1436        lower="-1.536"
 1437        upper="0.363"
 1438        effort="68.0"
 1439        velocity="14.66" />
 1440    </joint>
 1441    <link
 1442      name="right_hip_yaw_link">
 1443      <inertial>
 1444        <origin
 1445          xyz="-0.007191 -0.000149 -0.089220"
 1446          rpy="0 0 0" />
 1447        <mass
 1448          value="2.17" />
 1449        <inertia
 1450          ixx="0.025137"
 1451          ixy="0.000006"
 1452          ixz="0.002086"
 1453          iyy="0.025762"
 1454          iyz="0.000044"
 1455          izz="0.002787" />
 1456      </inertial>
 1457      <visual>
 1458        <origin
 1459          xyz="0 0 0"
 1460          rpy="0 0 0" />
 1461        <geometry>
 1462          <mesh
 1463            filename="meshes/Hip_Yaw_Right.STL" />
 1464        </geometry>
 1465        <material
 1466          name="">
 1467          <color
 1468            rgba="0.4 0.4 0.4 0.3" />
 1469        </material>
 1470      </visual>
 1471      <collision>
 1472        <origin
 1473          xyz="-0.015 0 -0.135"
 1474          rpy="1.5708 0 0" />
 1475        <geometry>
 1476          <cylinder radius="0.055" length="0.09" />
 1477        </geometry>
 1478      </collision>
 1479    </link>
 1480    <joint
 1481      name="right_hip_yaw_joint"
 1482      type="revolute">
 1483      <origin
 1484        xyz="0 0 -0.081854"
 1485        rpy="0 0 0" />
 1486      <parent
 1487        link="right_hip_roll_link" />
 1488      <child
 1489        link="right_hip_yaw_link" />
 1490      <axis
 1491        xyz="0 0 1" />
 1492      <limit
 1493        lower="-1.076"
 1494        upper="1.062"
 1495        effort="68.0"
 1496        velocity="14.66" />
 1497    </joint>
 1498    <link
 1499      name="right_knee_pitch_link">
 1500      <inertial>
 1501        <origin
 1502          xyz="-0.005741 -0.000541 -0.122602"
 1503          rpy="0 0 0" />
 1504        <mass
 1505          value="1.82" />
 1506        <inertia
 1507          ixx="0.035098"
 1508          ixy="-0.000009"
 1509          ixz="0.001554"
 1510          iyy="0.034958"
 1511          iyz="-0.000086"
 1512          izz="0.002039" />
 1513      </inertial>
 1514      <visual>
 1515        <origin
 1516          xyz="0 0 0"
 1517          rpy="0 0 0" />
 1518        <geometry>
 1519          <mesh
 1520            filename="meshes/Shank_Right.STL" />
 1521        </geometry>
 1522        <material
 1523          name="">
 1524          <color
 1525            rgba="0.4 0.4 0.4 0.3" />
 1526        </material>
 1527      </visual>
 1528      <collision>
 1529        <origin
 1530          xyz="0 0 -0.15"
 1531          rpy="0 0 0" />
 1532        <geometry>
 1533          <box size="0.1 0.08 0.14" />
 1534        </geometry>
 1535      </collision>
 1536    </link>
 1537    <joint
 1538      name="right_knee_pitch_joint"
 1539      type="revolute">
 1540      <origin
 1541        xyz="-0.014 0 -0.134"
 1542        rpy="0 0 0" />
 1543      <parent
 1544        link="right_hip_yaw_link" />
 1545      <child
 1546        link="right_knee_pitch_link" />
 1547      <axis
 1548        xyz="0 1 0" />
 1549      <limit
 1550        lower="0"
 1551        upper="2.145"
 1552        effort="130.5"
 1553        velocity="14.76" />
 1554    </joint>
 1555    <link
 1556      name="right_ankle_pitch_link">
 1557      <inertial>
 1558        <origin
 1559          xyz="-0.003722 0.000000 -0.007981"
 1560          rpy="0 0 0" />
 1561        <mass
 1562          value="0.073" />
 1563        <inertia
 1564          ixx="0.000012"
 1565          ixy="0.000000"
 1566          ixz="0.000003"
 1567          iyy="0.000029"
 1568          iyz="0.000000"
 1569          izz="0.000025" />
 1570      </inertial>
 1571      <visual>
 1572        <origin
 1573          xyz="0 0 0"
 1574          rpy="0 0 0" />
 1575        <geometry>
 1576          <mesh
 1577            filename="meshes/Ankle_Cross_Right.STL" />
 1578        </geometry>
 1579        <material
 1580          name="">
 1581          <color
 1582            rgba="0.4 0.4 0.4 0.3" />
 1583        </material>
 1584      </visual>
 1585    </link>
 1586    <joint
 1587      name="right_ankle_pitch_joint"
 1588      type="revolute">
 1589      <origin
 1590        xyz="0 0 -0.28"
 1591        rpy="0 0 0" />
 1592      <parent
 1593        link="right_knee_pitch_link" />
 1594      <child
 1595        link="right_ankle_pitch_link" />
 1596      <axis
 1597        xyz="0 1 0" />
 1598      <limit
 1599        lower="-0.87"
 1600        upper="0.35"
 1601        effort="73.1"
 1602        velocity="12.57" />
 1603    </joint>
 1604    <link
 1605      name="right_ankle_roll_link">
 1606      <inertial>
 1607        <origin
 1608          xyz="-0.000248 0.000000 -0.009140"
 1609          rpy="0 0 0" />
 1610        <mass
 1611          value="0.685" />
 1612        <inertia
 1613          ixx="0.001738"
 1614          ixy="0.000000"
 1615          ixz="-0.000147"
 1616          iyy="0.002385"
 1617          iyz="0.000000"
 1618          izz="0.002671" />
 1619      </inertial>
 1620      <visual>
 1621        <origin
 1622          xyz="0 0 0"
 1623          rpy="0 0 0" />
 1624        <geometry>
 1625          <mesh
 1626            filename="meshes/right_foot_link.STL" />
 1627        </geometry>
 1628        <material
 1629          name="">
 1630          <color
 1631            rgba="0.4 0.4 0.4 0.3" />
 1632        </material>
 1633      </visual>
 1634      <collision>
 1635        <origin
 1636          xyz="0.0101079 0 -0.0214208"
 1637          rpy="0 0 0" />
 1638        <geometry>
 1639          <box size="0.224868 0.1 0.04366" />
 1640        </geometry>
 1641      </collision>
 1642    </link>
 1643    <joint
 1644      name="right_ankle_roll_joint"
 1645      type="revolute">
 1646      <origin
 1647        xyz="0 -0.00025 -0.012"
 1648        rpy="0 0 0" />
 1649      <parent
 1650        link="right_ankle_pitch_link" />
 1651      <child
 1652        link="right_ankle_roll_link" />
 1653      <axis
 1654        xyz="1 0 0" />
 1655      <limit
 1656        lower="-0.44"
 1657        upper="0.44"
 1658        effort="17.2"
 1659        velocity="12.57" />
 1660    </joint>
 1661  
 1662    <link name="head_realsense_rgb_link" />
 1663    <joint name="head_realsense_rgb_joint" type="fixed">
 1664      <origin xyz="0.063961 -0.0115 0.108406" rpy="-1.71042267 0 -1.570796" />
 1665      <parent link="aahead_pitch_link" />
 1666      <child link="head_realsense_rgb_link" />
 1667    </joint>
 1668  </robot>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0" encoding="utf-8"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0" encoding="utf-8"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;!-- This URDF was automatically created by SolidWorks to URDF Exporter! Originally created by Stephen Brawner (brawner@gmail.com) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | Commit Version: 1.6.0-4-g7f85cfe  Build Version: 1.6.7995.38578 | Statement / continuation | Contributes Commit Version: 1.6.0-4-g7f85cfe Build Version: 1.6.7995.38578 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; | Statement / continuation | Contributes For more information, please see http://wiki.ros.org/sw_urdf_exporter --&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | &lt;robot | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 6 | name="T1_7dof"&gt; | Configuration field | Sets name to "T1_7dof"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 352 | xyz="-0.00046851 0.062372 0.0015178" | Configuration field | Sets xyz to "-0.00046851 0.062372 0.0015178". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 355 | value="0.5570" /&gt; | Configuration field | Sets value to "0.5570" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 357 | ixx="0.001673" | Configuration field | Sets ixx to "0.001673". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | ixy="-1.2E-05" | Configuration field | Sets ixy to "-1.2E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | ixz="0" | Configuration field | Sets ixz to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | iyy="0.000214" | Configuration field | Sets iyy to "0.000214". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | iyz="4E-06" | Configuration field | Sets iyz to "4E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | izz="0.001608" /&gt; | Configuration field | Sets izz to "0.001608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 364 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 365 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 366 | xyz="0 0.08 0" | Configuration field | Sets xyz to "0 0.08 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 369 | &lt;cylinder radius="0.04" length="0.14" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 370 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 371 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 372 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 373 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 374 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 377 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 378 | filename="meshes/AL4.STL" /&gt; | Configuration field | Sets filename to "meshes/AL4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 380 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 381 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 383 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 385 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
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
| 406 | name="left_wrist_pitch_link"&gt; | Configuration field | Sets name to "left_wrist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 408 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 409 | xyz="-3.8402E-05 0.036076 0.0056711" | Configuration field | Sets xyz to "-3.8402E-05 0.036076 0.0056711". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 412 | value="0.43402" /&gt; | Configuration field | Sets value to "0.43402" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 414 | ixx="0.000823" | Configuration field | Sets ixx to "0.000823". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | ixy="0" | Configuration field | Sets ixy to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | ixz="0" | Configuration field | Sets ixz to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | iyy="0.000216" | Configuration field | Sets iyy to "0.000216". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | iyz="9.8E-05" | Configuration field | Sets iyz to "9.8E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | izz="0.000785" /&gt; | Configuration field | Sets izz to "0.000785" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 421 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 422 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 423 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 426 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 427 | filename="meshes/AL5.STL" /&gt; | Configuration field | Sets filename to "meshes/AL5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 429 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 430 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 432 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 434 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 435 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 436 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 437 | name="left_wrist_pitch_joint" | Configuration field | Sets name to "left_wrist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 440 | xyz="0 0.105 0.00025" | Configuration field | Sets xyz to "0 0.105 0.00025". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 443 | link="left_elbow_yaw_link" /&gt; | Configuration field | Sets link to "left_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 445 | link="left_wrist_pitch_link" /&gt; | Configuration field | Sets link to "left_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 447 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 449 | lower="-2.5821" | Configuration field | Sets lower to "-2.5821". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | upper="2.5821" | Configuration field | Sets upper to "2.5821". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | effort="7" | Configuration field | Sets effort to "7". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 454 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 455 | name="left_wrist_yaw_link"&gt; | Configuration field | Sets name to "left_wrist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 457 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 458 | xyz="-0.00072939 0.056578 -0.0056257" | Configuration field | Sets xyz to "-0.00072939 0.056578 -0.0056257". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 461 | value="0.47922" /&gt; | Configuration field | Sets value to "0.47922" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 463 | ixx="0.001171" | Configuration field | Sets ixx to "0.001171". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | ixy="-1.5E-05" | Configuration field | Sets ixy to "-1.5E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | ixz="-1E-06" | Configuration field | Sets ixz to "-1E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | iyy="0.000166" | Configuration field | Sets iyy to "0.000166". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | iyz="-1.5E-05" | Configuration field | Sets iyz to "-1.5E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | izz="0.001138" /&gt; | Configuration field | Sets izz to "0.001138" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 470 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 471 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 472 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 475 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 476 | filename="meshes/AL6.STL" /&gt; | Configuration field | Sets filename to "meshes/AL6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 478 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 479 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 481 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 483 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 484 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 485 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 486 | name="left_wrist_yaw_joint" | Configuration field | Sets name to "left_wrist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 489 | xyz="0 0.042 0" | Configuration field | Sets xyz to "0 0.042 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 492 | link="left_wrist_pitch_link" /&gt; | Configuration field | Sets link to "left_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 494 | link="left_wrist_yaw_link" /&gt; | Configuration field | Sets link to "left_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 496 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 498 | lower="-1.8185" | Configuration field | Sets lower to "-1.8185". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | upper="1.4261" | Configuration field | Sets upper to "1.4261". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 503 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 504 | name="left_wrist_roll_link"&gt; | Configuration field | Sets name to "left_wrist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 506 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 507 | xyz="-0.0067917 0.06373 0.011867" | Configuration field | Sets xyz to "-0.0067917 0.06373 0.011867". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 510 | value="0.30603" /&gt; | Configuration field | Sets value to "0.30603" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 512 | ixx="0.002302" | Configuration field | Sets ixx to "0.002302". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | iyy="0.000307" | Configuration field | Sets iyy to "0.000307". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | iyz="-0.000108" | Configuration field | Sets iyz to "-0.000108". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | izz="0.002439" /&gt; | Configuration field | Sets izz to "0.002439" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 519 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 520 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 521 | xyz="0 0.1 0" | Configuration field | Sets xyz to "0 0.1 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 524 | &lt;cylinder radius="0.06" length="0.15" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 525 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 526 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 527 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 528 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 529 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 532 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 533 | filename="meshes/AL7.STL" /&gt; | Configuration field | Sets filename to "meshes/AL7.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 535 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 536 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 538 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 540 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 541 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 542 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 543 | name="left_wrist_roll_joint" | Configuration field | Sets name to "left_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 546 | xyz="0.00475 0.07 0.0015" | Configuration field | Sets xyz to "0.00475 0.07 0.0015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 549 | link="left_wrist_yaw_link" /&gt; | Configuration field | Sets link to "left_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 551 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 553 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 555 | lower="-0.758" | Configuration field | Sets lower to "-0.758". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | upper="1.4285" | Configuration field | Sets upper to "1.4285". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | effort="7" | Configuration field | Sets effort to "7". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 560 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 561 | name="right_shoulder_pitch_link"&gt; | Configuration field | Sets name to "right_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 563 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 564 | xyz="-0.000677 -0.044974 0.000000" | Configuration field | Sets xyz to "-0.000677 -0.044974 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 567 | value="0.53" /&gt; | Configuration field | Sets value to "0.53" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 569 | ixx="0.001293" | Configuration field | Sets ixx to "0.001293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | ixy="-0.000017" | Configuration field | Sets ixy to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | iyy="0.000293" | Configuration field | Sets iyy to "0.000293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | izz="0.001367" /&gt; | Configuration field | Sets izz to "0.001367" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 576 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 577 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 578 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 581 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 582 | filename="meshes/AR1.STL" /&gt; | Configuration field | Sets filename to "meshes/AR1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 584 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 585 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 587 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 589 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 590 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 591 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 592 | xyz="0 -0.047 0" | Configuration field | Sets xyz to "0 -0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 595 | &lt;cylinder radius="0.03" length="0.07" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 596 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 597 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 598 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 599 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 600 | name="right_shoulder_pitch_joint" | Configuration field | Sets name to "right_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 603 | xyz="0.0575 -0.1063 0.219" | Configuration field | Sets xyz to "0.0575 -0.1063 0.219". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | rpy="0 0.00088113 0" /&gt; | Configuration field | Sets rpy to "0 0.00088113 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 606 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 608 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 610 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 612 | lower="-3.276" | Configuration field | Sets lower to "-3.276". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | upper="1.196" | Configuration field | Sets upper to "1.196". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 617 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 618 | name="right_shoulder_roll_link"&gt; | Configuration field | Sets name to "right_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 620 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 621 | xyz="0.003862 -0.037976 0.000000" | Configuration field | Sets xyz to "0.003862 -0.037976 0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 624 | value="0.160" /&gt; | Configuration field | Sets value to "0.160" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 626 | ixx="0.000345" | Configuration field | Sets ixx to "0.000345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | ixy="-0.000008" | Configuration field | Sets ixy to "-0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | iyy="0.000177" | Configuration field | Sets iyy to "0.000177". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | izz="0.000401" /&gt; | Configuration field | Sets izz to "0.000401" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 633 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 634 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 635 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 638 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 639 | filename="meshes/AR2.STL" /&gt; | Configuration field | Sets filename to "meshes/AR2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 641 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 642 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 644 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 646 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 647 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 648 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 649 | name="right_shoulder_roll_joint" | Configuration field | Sets name to "right_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 652 | xyz="0 -0.047 0" | Configuration field | Sets xyz to "0 -0.047 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 655 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 657 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 659 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 661 | lower="-1.736" | Configuration field | Sets lower to "-1.736". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | upper="1.623" | Configuration field | Sets upper to "1.623". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 666 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 667 | name="right_elbow_pitch_link"&gt; | Configuration field | Sets name to "right_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 669 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 670 | xyz="0.000000 -0.085353 -0.000099" | Configuration field | Sets xyz to "0.000000 -0.085353 -0.000099". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 673 | value="1.02" /&gt; | Configuration field | Sets value to "1.02" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 675 | ixx="0.012869" | Configuration field | Sets ixx to "0.012869". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | iyy="0.000621" | Configuration field | Sets iyy to "0.000621". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | iyz="0.000024" | Configuration field | Sets iyz to "0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | izz="0.012798" /&gt; | Configuration field | Sets izz to "0.012798" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 682 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 683 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 684 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 687 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 688 | filename="meshes/AR3.STL" /&gt; | Configuration field | Sets filename to "meshes/AR3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 690 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 691 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 693 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 695 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 696 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 697 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 698 | xyz="0 -0.07 0" | Configuration field | Sets xyz to "0 -0.07 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 699 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 701 | &lt;cylinder radius="0.03" length="0.19" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 702 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 703 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 704 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 705 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 706 | name="right_elbow_pitch_joint" | Configuration field | Sets name to "right_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 709 | xyz="0.00025 -0.0605 0" | Configuration field | Sets xyz to "0.00025 -0.0605 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 712 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 714 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 716 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 718 | lower="-2.235" | Configuration field | Sets lower to "-2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | upper="2.235" | Configuration field | Sets upper to "2.235". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 723 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 724 | name="right_elbow_yaw_link"&gt; | Configuration field | Sets name to "right_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 726 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 727 | xyz="-0.0004573 -0.067734 0.0017465" | Configuration field | Sets xyz to "-0.0004573 -0.067734 0.0017465". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 730 | value="0.5570" /&gt; | Configuration field | Sets value to "0.5570" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 732 | ixx="0.002292" | Configuration field | Sets ixx to "0.002292". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | ixy="1.4E-05" | Configuration field | Sets ixy to "1.4E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 734 | ixz="0" | Configuration field | Sets ixz to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | iyy="0.000234" | Configuration field | Sets iyy to "0.000234". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | iyz="-5E-06" | Configuration field | Sets iyz to "-5E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | izz="0.002223" /&gt; | Configuration field | Sets izz to "0.002223" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 739 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 740 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 741 | xyz="0 -0.08 0" | Configuration field | Sets xyz to "0 -0.08 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 744 | &lt;cylinder radius="0.04" length="0.14" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 745 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 746 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 747 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 748 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 749 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 752 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 753 | filename="meshes/AR4.STL" /&gt; | Configuration field | Sets filename to "meshes/AR4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 755 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 756 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 758 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 760 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 761 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 762 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 763 | name="right_elbow_yaw_joint" | Configuration field | Sets name to "right_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 764 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 766 | xyz="0 -0.1471 0" | Configuration field | Sets xyz to "0 -0.1471 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 769 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 771 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 773 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 775 | lower="-1.658" | Configuration field | Sets lower to "-1.658". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 776 | upper="2.077" | Configuration field | Sets upper to "2.077". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 780 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 781 | name="right_wrist_pitch_link"&gt; | Configuration field | Sets name to "right_wrist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 783 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 784 | xyz="3.7355E-05 -0.035638 0.0053147" | Configuration field | Sets xyz to "3.7355E-05 -0.035638 0.0053147". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 787 | value="0.43402" /&gt; | Configuration field | Sets value to "0.43402" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 789 | ixx="0.000836" | Configuration field | Sets ixx to "0.000836". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | ixy="0" | Configuration field | Sets ixy to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 791 | ixz="0" | Configuration field | Sets ixz to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | iyy="0.00022" | Configuration field | Sets iyy to "0.00022". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | iyz="-9.5E-05" | Configuration field | Sets iyz to "-9.5E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | izz="0.000797" /&gt; | Configuration field | Sets izz to "0.000797" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 796 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 797 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 798 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 801 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 802 | filename="meshes/AR5.STL" /&gt; | Configuration field | Sets filename to "meshes/AR5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 804 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 805 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 807 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 809 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 810 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 811 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 812 | name="right_wrist_pitch_joint" | Configuration field | Sets name to "right_wrist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 815 | xyz="0 -0.105 0.00025" | Configuration field | Sets xyz to "0 -0.105 0.00025". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 818 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 820 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 822 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 824 | lower="-2.5821" | Configuration field | Sets lower to "-2.5821". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | upper="2.5821" | Configuration field | Sets upper to "2.5821". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | effort="7" | Configuration field | Sets effort to "7". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 829 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 830 | name="right_wrist_yaw_link"&gt; | Configuration field | Sets name to "right_wrist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 832 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 833 | xyz="-0.0011437 -0.056205 -0.0056621" | Configuration field | Sets xyz to "-0.0011437 -0.056205 -0.0056621". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 836 | value="0.47922" /&gt; | Configuration field | Sets value to "0.47922" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 838 | ixx="0.001238" | Configuration field | Sets ixx to "0.001238". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | ixy="2.4E-05" | Configuration field | Sets ixy to "2.4E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | ixz="-1E-06" | Configuration field | Sets ixz to "-1E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | iyy="0.000182" | Configuration field | Sets iyy to "0.000182". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | iyz="1.4E-05" | Configuration field | Sets iyz to "1.4E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | izz="0.00121" /&gt; | Configuration field | Sets izz to "0.00121" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 845 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 846 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 847 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 850 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 851 | filename="meshes/AR6.STL" /&gt; | Configuration field | Sets filename to "meshes/AR6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 853 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 854 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 856 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 857 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 858 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 859 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 860 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 861 | name="right_wrist_yaw_joint" | Configuration field | Sets name to "right_wrist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 864 | xyz="0 -0.042 0" | Configuration field | Sets xyz to "0 -0.042 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 867 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 869 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 871 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 873 | lower="-1.4261" | Configuration field | Sets lower to "-1.4261". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | upper="1.8185" | Configuration field | Sets upper to "1.8185". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | effort="38.3" | Configuration field | Sets effort to "38.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | velocity="17.59" /&gt; | Configuration field | Sets velocity to "17.59" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 878 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 879 | name="right_wrist_roll_link"&gt; | Configuration field | Sets name to "right_wrist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 881 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 882 | xyz="-0.0047758 -0.064411 0.011992" | Configuration field | Sets xyz to "-0.0047758 -0.064411 0.011992". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 884 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 885 | value="0.30603" /&gt; | Configuration field | Sets value to "0.30603" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 887 | ixx="0.002287" | Configuration field | Sets ixx to "0.002287". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | ixy="-0.000002" | Configuration field | Sets ixy to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | iyy="0.000292" | Configuration field | Sets iyy to "0.000292". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | iyz="-0.000102" | Configuration field | Sets iyz to "-0.000102". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | izz="0.002418" /&gt; | Configuration field | Sets izz to "0.002418" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 894 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 895 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 896 | xyz="0 -0.1 0" | Configuration field | Sets xyz to "0 -0.1 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 899 | &lt;cylinder radius="0.06" length="0.15" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 900 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 901 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 902 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 903 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 904 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 907 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 908 | filename="meshes/AR7.STL" /&gt; | Configuration field | Sets filename to "meshes/AR7.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 910 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 911 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 913 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 915 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 916 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 917 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 918 | name="right_wrist_roll_joint" | Configuration field | Sets name to "right_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 921 | xyz="0.00475 -0.07 0.0015" | Configuration field | Sets xyz to "0.00475 -0.07 0.0015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 924 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 926 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 928 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 929 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 930 | lower="-1.4285" | Configuration field | Sets lower to "-1.4285". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | upper="0.758" | Configuration field | Sets upper to "0.758". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | effort="7" | Configuration field | Sets effort to "7". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | velocity="41.89" /&gt; | Configuration field | Sets velocity to "41.89" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 935 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 936 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 937 | name="waist_yaw_link"&gt; | Configuration field | Sets name to "waist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 939 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 940 | xyz="0.002284 0.000003 0.007301" | Configuration field | Sets xyz to "0.002284 0.000003 0.007301". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 943 | value="2.581" /&gt; | Configuration field | Sets value to "2.581" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 945 | ixx="0.005289" | Configuration field | Sets ixx to "0.005289". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | ixz="0.000207" | Configuration field | Sets ixz to "0.000207". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 948 | iyy="0.005299" | Configuration field | Sets iyy to "0.005299". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 950 | izz="0.004821" /&gt; | Configuration field | Sets izz to "0.004821" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 952 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 953 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 954 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 956 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 957 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 958 | filename="meshes/Waist.STL" /&gt; | Configuration field | Sets filename to "meshes/Waist.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 959 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 960 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 961 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 963 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 964 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 965 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 966 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 967 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 968 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 971 | &lt;cylinder radius="0.06" length="0.1" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 972 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 973 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 974 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 975 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 976 | name="waist_yaw_joint" | Configuration field | Sets name to "waist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 977 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 978 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 979 | xyz="0.0625 0 -0.1155" | Configuration field | Sets xyz to "0.0625 0 -0.1155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 981 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 982 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 983 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 984 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 985 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 986 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 987 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 988 | lower="-1.012" | Configuration field | Sets lower to "-1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 989 | upper="1.012" | Configuration field | Sets upper to "1.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 991 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 992 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 993 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 994 | name="left_hip_pitch_link"&gt; | Configuration field | Sets name to "left_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 995 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 996 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 997 | xyz="0.000534 -0.007296 -0.018083" | Configuration field | Sets xyz to "0.000534 -0.007296 -0.018083". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 998 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 999 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1000 | value="1.021" /&gt; | Configuration field | Sets value to "1.021" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1002 | ixx="0.001805" | Configuration field | Sets ixx to "0.001805". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | ixy="0.000006" | Configuration field | Sets ixy to "0.000006". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | ixz="-0.000015" | Configuration field | Sets ixz to "-0.000015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1005 | iyy="0.001421" | Configuration field | Sets iyy to "0.001421". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1006 | iyz="0.000080" | Configuration field | Sets iyz to "0.000080". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1007 | izz="0.001292" /&gt; | Configuration field | Sets izz to "0.001292" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1009 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1010 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1011 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1012 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1014 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1015 | filename="meshes/Hip_Pitch_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Pitch_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1016 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1017 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1018 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1019 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1020 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1021 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1022 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1023 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1024 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1025 | xyz="-0.002 0 -0.02" | Configuration field | Sets xyz to "-0.002 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1027 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1028 | &lt;cylinder radius="0.045" length="0.085" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1029 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1030 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1031 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1032 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1033 | name="left_hip_pitch_joint" | Configuration field | Sets name to "left_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1034 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1036 | xyz="0 0.106 0" | Configuration field | Sets xyz to "0 0.106 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1037 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1038 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1039 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1041 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1043 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1045 | lower="-2.967" | Configuration field | Sets lower to "-2.967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1046 | upper="2.191" | Configuration field | Sets upper to "2.191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1047 | effort="98.8" | Configuration field | Sets effort to "98.8". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1048 | velocity="15.29" /&gt; | Configuration field | Sets velocity to "15.29" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1050 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1051 | name="left_hip_roll_link"&gt; | Configuration field | Sets name to "left_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1052 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1053 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1054 | xyz="0.001101 0.000024 -0.053750" | Configuration field | Sets xyz to "0.001101 0.000024 -0.053750". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1055 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1056 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1057 | value="0.385" /&gt; | Configuration field | Sets value to "0.385" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1059 | ixx="0.001517" | Configuration field | Sets ixx to "0.001517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1060 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1061 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1062 | iyy="0.001743" | Configuration field | Sets iyy to "0.001743". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1063 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1064 | izz="0.000515" /&gt; | Configuration field | Sets izz to "0.000515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1065 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1066 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1067 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1068 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1069 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1070 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1071 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1072 | filename="meshes/Hip_Roll_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Roll_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1073 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1074 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1075 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1076 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1077 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1079 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1080 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1081 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1082 | xyz="0 0 -0.11" | Configuration field | Sets xyz to "0 0 -0.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1083 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1084 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1085 | &lt;cylinder radius="0.045" length="0.08" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1086 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1087 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1088 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1089 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1090 | name="left_hip_roll_joint" | Configuration field | Sets name to "left_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1091 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1092 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1093 | xyz="0 0 -0.02" | Configuration field | Sets xyz to "0 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1094 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1096 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1098 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1099 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1100 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1102 | lower="-0.363" | Configuration field | Sets lower to "-0.363". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1103 | upper="1.536" | Configuration field | Sets upper to "1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1104 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1105 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1106 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1107 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1108 | name="left_hip_yaw_link"&gt; | Configuration field | Sets name to "left_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1109 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1110 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1111 | xyz="-0.007233 0.000206 -0.089184" | Configuration field | Sets xyz to "-0.007233 0.000206 -0.089184". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1112 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1113 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1114 | value="2.166" /&gt; | Configuration field | Sets value to "2.166" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1116 | ixx="0.025108" | Configuration field | Sets ixx to "0.025108". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1117 | ixy="-0.000007" | Configuration field | Sets ixy to "-0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1118 | ixz="0.002094" | Configuration field | Sets ixz to "0.002094". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1119 | iyy="0.025733" | Configuration field | Sets iyy to "0.025733". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | iyz="-0.000050" | Configuration field | Sets iyz to "-0.000050". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1121 | izz="0.002787" /&gt; | Configuration field | Sets izz to "0.002787" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1123 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1124 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1125 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1126 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1127 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1128 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1129 | filename="meshes/Hip_Yaw_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Yaw_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1130 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1131 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1132 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1133 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1134 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1136 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1137 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1138 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1139 | xyz="-0.015 0 -0.135" | Configuration field | Sets xyz to "-0.015 0 -0.135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1140 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1141 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1142 | &lt;cylinder radius="0.055" length="0.09" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1143 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1144 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1145 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1146 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1147 | name="left_hip_yaw_joint" | Configuration field | Sets name to "left_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1148 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1150 | xyz="0 0 -0.081854" | Configuration field | Sets xyz to "0 0 -0.081854". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1151 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1152 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1153 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1155 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1157 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1158 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1159 | lower="-1.076" | Configuration field | Sets lower to "-1.076". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1160 | upper="1.062" | Configuration field | Sets upper to "1.062". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1161 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1162 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1163 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1164 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1165 | name="left_knee_pitch_link"&gt; | Configuration field | Sets name to "left_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1166 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1167 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1168 | xyz="-0.006012 0.000259 -0.124318" | Configuration field | Sets xyz to "-0.006012 0.000259 -0.124318". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1169 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1170 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1171 | value="1.82" /&gt; | Configuration field | Sets value to "1.82" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1172 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1173 | ixx="0.034618" | Configuration field | Sets ixx to "0.034618". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | ixy="0.000011" | Configuration field | Sets ixy to "0.000011". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | ixz="0.001561" | Configuration field | Sets ixz to "0.001561". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1176 | iyy="0.034539" | Configuration field | Sets iyy to "0.034539". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1177 | iyz="0.000197" | Configuration field | Sets iyz to "0.000197". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1178 | izz="0.001934" /&gt; | Configuration field | Sets izz to "0.001934" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1180 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1181 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1182 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1185 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1186 | filename="meshes/Shank_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Shank_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1187 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1188 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1189 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1190 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1191 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1193 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1194 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1195 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1196 | xyz="0 0 -0.15" | Configuration field | Sets xyz to "0 0 -0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1197 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1198 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1199 | &lt;box size="0.1 0.08 0.14" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1200 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1201 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1202 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1203 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1204 | name="left_knee_pitch_joint" | Configuration field | Sets name to "left_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1205 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1207 | xyz="-0.014 0 -0.134" | Configuration field | Sets xyz to "-0.014 0 -0.134". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1208 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1209 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1210 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1211 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1212 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1214 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1216 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1217 | upper="2.145" | Configuration field | Sets upper to "2.145". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1218 | effort="130.5" | Configuration field | Sets effort to "130.5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1219 | velocity="14.76" /&gt; | Configuration field | Sets velocity to "14.76" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1221 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1222 | name="left_ankle_pitch_link"&gt; | Configuration field | Sets name to "left_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1223 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1224 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1225 | xyz="-0.003722 0.000000 -0.007981" | Configuration field | Sets xyz to "-0.003722 0.000000 -0.007981". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1226 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1227 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1228 | value="0.073" /&gt; | Configuration field | Sets value to "0.073" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1229 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1230 | ixx="0.000012" | Configuration field | Sets ixx to "0.000012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1231 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1232 | ixz="0.000003" | Configuration field | Sets ixz to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | iyy="0.000029" | Configuration field | Sets iyy to "0.000029". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1235 | izz="0.000025" /&gt; | Configuration field | Sets izz to "0.000025" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1236 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1237 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1238 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1239 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1241 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1242 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1243 | filename="meshes/Ankle_Cross_Left.STL" /&gt; | Configuration field | Sets filename to "meshes/Ankle_Cross_Left.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1244 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1245 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1246 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1247 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1248 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1250 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1251 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1252 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1253 | name="left_ankle_pitch_joint" | Configuration field | Sets name to "left_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1255 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1256 | xyz="0 0 -0.28" | Configuration field | Sets xyz to "0 0 -0.28". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1257 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1258 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1259 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1260 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1261 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1262 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1263 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1265 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1266 | upper="0.35" | Configuration field | Sets upper to "0.35". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | effort="73.1" | Configuration field | Sets effort to "73.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1268 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1269 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1270 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1271 | name="left_ankle_roll_link"&gt; | Configuration field | Sets name to "left_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1273 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1274 | xyz="-0.000249 0.000000 -0.009140" | Configuration field | Sets xyz to "-0.000249 0.000000 -0.009140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1275 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1276 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1277 | value="0.685" /&gt; | Configuration field | Sets value to "0.685" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1279 | ixx="0.001738" | Configuration field | Sets ixx to "0.001738". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1280 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | ixz="-0.000147" | Configuration field | Sets ixz to "-0.000147". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1282 | iyy="0.002385" | Configuration field | Sets iyy to "0.002385". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1283 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1284 | izz="0.002671" /&gt; | Configuration field | Sets izz to "0.002671" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1285 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1286 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1287 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1288 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1290 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1291 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1292 | filename="meshes/left_foot_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_foot_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1293 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1294 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1295 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1296 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1297 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1298 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1299 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1300 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1301 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1302 | xyz="0.0101079 0 -0.0214208" | Configuration field | Sets xyz to "0.0101079 0 -0.0214208". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1303 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1305 | &lt;box size="0.224868 0.1 0.04366" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1306 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1307 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1308 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1309 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1310 | name="left_ankle_roll_joint" | Configuration field | Sets name to "left_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1311 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1312 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1313 | xyz="0 0.00025 -0.012" | Configuration field | Sets xyz to "0 0.00025 -0.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1314 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1315 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1316 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1317 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1318 | link="left_ankle_roll_link" /&gt; | Configuration field | Sets link to "left_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1320 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1322 | lower="-0.44" | Configuration field | Sets lower to "-0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1323 | upper="0.44" | Configuration field | Sets upper to "0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | effort="17.2" | Configuration field | Sets effort to "17.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1325 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1326 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1327 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1328 | name="right_hip_pitch_link"&gt; | Configuration field | Sets name to "right_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1330 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1331 | xyz="0.000534 0.007514 -0.018082" | Configuration field | Sets xyz to "0.000534 0.007514 -0.018082". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1332 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1333 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1334 | value="1.021" /&gt; | Configuration field | Sets value to "1.021" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1335 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1336 | ixx="0.001805" | Configuration field | Sets ixx to "0.001805". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1337 | ixy="-0.000008" | Configuration field | Sets ixy to "-0.000008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1338 | ixz="-0.000015" | Configuration field | Sets ixz to "-0.000015". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1339 | iyy="0.001421" | Configuration field | Sets iyy to "0.001421". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1340 | iyz="-0.000085" | Configuration field | Sets iyz to "-0.000085". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1341 | izz="0.001292" /&gt; | Configuration field | Sets izz to "0.001292" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1342 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1343 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1344 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1345 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1346 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1348 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1349 | filename="meshes/Hip_Pitch_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Pitch_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1350 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1351 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1352 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1353 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1354 | rgba="0.76 0.76 0.76 0.2" /&gt; | Configuration field | Sets rgba to "0.76 0.76 0.76 0.2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1355 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1356 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1357 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1358 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1359 | xyz="-0.002 0 -0.02" | Configuration field | Sets xyz to "-0.002 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1360 | rpy="0 1.5708 0" /&gt; | Configuration field | Sets rpy to "0 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1361 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1362 | &lt;cylinder radius="0.045" length="0.085" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1363 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1364 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1365 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1366 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1367 | name="right_hip_pitch_joint" | Configuration field | Sets name to "right_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1368 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1369 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1370 | xyz="0 -0.106 0" | Configuration field | Sets xyz to "0 -0.106 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1371 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1372 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1373 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1374 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1375 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1376 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1377 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1378 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1379 | lower="-2.967" | Configuration field | Sets lower to "-2.967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1380 | upper="2.191" | Configuration field | Sets upper to "2.191". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1381 | effort="98.8" | Configuration field | Sets effort to "98.8". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1382 | velocity="15.29" /&gt; | Configuration field | Sets velocity to "15.29" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1383 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1384 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1385 | name="right_hip_roll_link"&gt; | Configuration field | Sets name to "right_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1386 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1387 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1388 | xyz="0.001099 0.000024 -0.053748" | Configuration field | Sets xyz to "0.001099 0.000024 -0.053748". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1389 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1390 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1391 | value="0.385" /&gt; | Configuration field | Sets value to "0.385" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1392 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1393 | ixx="0.001517" | Configuration field | Sets ixx to "0.001517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1394 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1395 | ixz="0.000017" | Configuration field | Sets ixz to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1396 | iyy="0.001743" | Configuration field | Sets iyy to "0.001743". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1397 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1398 | izz="0.000515" /&gt; | Configuration field | Sets izz to "0.000515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1399 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1400 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1401 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1402 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1403 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1404 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1405 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1406 | filename="meshes/Hip_Roll_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Roll_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1407 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1408 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1409 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1410 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1411 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1412 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1413 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1414 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1415 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1416 | xyz="0 0 -0.11" | Configuration field | Sets xyz to "0 0 -0.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1417 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1418 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1419 | &lt;cylinder radius="0.045" length="0.08" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1420 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1421 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1422 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1423 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1424 | name="right_hip_roll_joint" | Configuration field | Sets name to "right_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1425 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1426 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1427 | xyz="0 0 -0.02" | Configuration field | Sets xyz to "0 0 -0.02". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1428 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1429 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1430 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1431 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1432 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1433 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1434 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1435 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1436 | lower="-1.536" | Configuration field | Sets lower to "-1.536". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1437 | upper="0.363" | Configuration field | Sets upper to "0.363". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1438 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1439 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1440 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1441 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1442 | name="right_hip_yaw_link"&gt; | Configuration field | Sets name to "right_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1443 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1444 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1445 | xyz="-0.007191 -0.000149 -0.089220" | Configuration field | Sets xyz to "-0.007191 -0.000149 -0.089220". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1446 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1447 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1448 | value="2.17" /&gt; | Configuration field | Sets value to "2.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1449 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1450 | ixx="0.025137" | Configuration field | Sets ixx to "0.025137". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1451 | ixy="0.000006" | Configuration field | Sets ixy to "0.000006". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1452 | ixz="0.002086" | Configuration field | Sets ixz to "0.002086". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1453 | iyy="0.025762" | Configuration field | Sets iyy to "0.025762". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1454 | iyz="0.000044" | Configuration field | Sets iyz to "0.000044". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1455 | izz="0.002787" /&gt; | Configuration field | Sets izz to "0.002787" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1456 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1457 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1458 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1459 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1460 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1461 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1462 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1463 | filename="meshes/Hip_Yaw_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Hip_Yaw_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1464 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1465 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1466 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1467 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1468 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1469 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1470 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1471 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1472 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1473 | xyz="-0.015 0 -0.135" | Configuration field | Sets xyz to "-0.015 0 -0.135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1474 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1475 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1476 | &lt;cylinder radius="0.055" length="0.09" /&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1477 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1478 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1479 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1480 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1481 | name="right_hip_yaw_joint" | Configuration field | Sets name to "right_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1482 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1483 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1484 | xyz="0 0 -0.081854" | Configuration field | Sets xyz to "0 0 -0.081854". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1485 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1486 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1487 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1488 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1489 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1490 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1491 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1492 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1493 | lower="-1.076" | Configuration field | Sets lower to "-1.076". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1494 | upper="1.062" | Configuration field | Sets upper to "1.062". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1495 | effort="68.0" | Configuration field | Sets effort to "68.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1496 | velocity="14.66" /&gt; | Configuration field | Sets velocity to "14.66" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1497 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1498 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1499 | name="right_knee_pitch_link"&gt; | Configuration field | Sets name to "right_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1500 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1501 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1502 | xyz="-0.005741 -0.000541 -0.122602" | Configuration field | Sets xyz to "-0.005741 -0.000541 -0.122602". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1503 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1504 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1505 | value="1.82" /&gt; | Configuration field | Sets value to "1.82" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1506 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1507 | ixx="0.035098" | Configuration field | Sets ixx to "0.035098". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1508 | ixy="-0.000009" | Configuration field | Sets ixy to "-0.000009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1509 | ixz="0.001554" | Configuration field | Sets ixz to "0.001554". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1510 | iyy="0.034958" | Configuration field | Sets iyy to "0.034958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1511 | iyz="-0.000086" | Configuration field | Sets iyz to "-0.000086". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1512 | izz="0.002039" /&gt; | Configuration field | Sets izz to "0.002039" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1513 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1514 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1515 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1516 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1517 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1518 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1519 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1520 | filename="meshes/Shank_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Shank_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1521 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1522 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1523 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1524 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1525 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1526 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1527 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1528 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1529 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1530 | xyz="0 0 -0.15" | Configuration field | Sets xyz to "0 0 -0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1531 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1532 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1533 | &lt;box size="0.1 0.08 0.14" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1534 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1535 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1536 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1537 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1538 | name="right_knee_pitch_joint" | Configuration field | Sets name to "right_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1539 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1540 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1541 | xyz="-0.014 0 -0.134" | Configuration field | Sets xyz to "-0.014 0 -0.134". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1542 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1543 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1544 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1545 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1546 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1547 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1548 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1549 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1550 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1551 | upper="2.145" | Configuration field | Sets upper to "2.145". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1552 | effort="130.5" | Configuration field | Sets effort to "130.5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1553 | velocity="14.76" /&gt; | Configuration field | Sets velocity to "14.76" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1554 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1555 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1556 | name="right_ankle_pitch_link"&gt; | Configuration field | Sets name to "right_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1557 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1558 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1559 | xyz="-0.003722 0.000000 -0.007981" | Configuration field | Sets xyz to "-0.003722 0.000000 -0.007981". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1560 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1561 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1562 | value="0.073" /&gt; | Configuration field | Sets value to "0.073" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1563 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1564 | ixx="0.000012" | Configuration field | Sets ixx to "0.000012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1565 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1566 | ixz="0.000003" | Configuration field | Sets ixz to "0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1567 | iyy="0.000029" | Configuration field | Sets iyy to "0.000029". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1568 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1569 | izz="0.000025" /&gt; | Configuration field | Sets izz to "0.000025" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1570 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1571 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1572 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1573 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1574 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1575 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1576 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1577 | filename="meshes/Ankle_Cross_Right.STL" /&gt; | Configuration field | Sets filename to "meshes/Ankle_Cross_Right.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1578 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1579 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1580 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1581 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1582 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1583 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1584 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1585 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1586 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1587 | name="right_ankle_pitch_joint" | Configuration field | Sets name to "right_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1588 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1589 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1590 | xyz="0 0 -0.28" | Configuration field | Sets xyz to "0 0 -0.28". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1591 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1592 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1593 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1594 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1595 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1596 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1597 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1598 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1599 | lower="-0.87" | Configuration field | Sets lower to "-0.87". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1600 | upper="0.35" | Configuration field | Sets upper to "0.35". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1601 | effort="73.1" | Configuration field | Sets effort to "73.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1602 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1603 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1604 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1605 | name="right_ankle_roll_link"&gt; | Configuration field | Sets name to "right_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1606 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1607 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1608 | xyz="-0.000248 0.000000 -0.009140" | Configuration field | Sets xyz to "-0.000248 0.000000 -0.009140". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1609 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1610 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1611 | value="0.685" /&gt; | Configuration field | Sets value to "0.685" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1612 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1613 | ixx="0.001738" | Configuration field | Sets ixx to "0.001738". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1614 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1615 | ixz="-0.000147" | Configuration field | Sets ixz to "-0.000147". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1616 | iyy="0.002385" | Configuration field | Sets iyy to "0.002385". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1617 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1618 | izz="0.002671" /&gt; | Configuration field | Sets izz to "0.002671" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1619 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1620 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1621 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1622 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1623 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1624 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1625 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1626 | filename="meshes/right_foot_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_foot_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1627 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1628 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1629 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1630 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1631 | rgba="0.4 0.4 0.4 0.3" /&gt; | Configuration field | Sets rgba to "0.4 0.4 0.4 0.3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1632 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1633 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1634 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1635 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1636 | xyz="0.0101079 0 -0.0214208" | Configuration field | Sets xyz to "0.0101079 0 -0.0214208". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1637 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1638 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1639 | &lt;box size="0.224868 0.1 0.04366" /&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1640 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1641 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1642 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1643 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1644 | name="right_ankle_roll_joint" | Configuration field | Sets name to "right_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1645 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1646 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1647 | xyz="0 -0.00025 -0.012" | Configuration field | Sets xyz to "0 -0.00025 -0.012". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1648 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1649 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1650 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1651 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1652 | link="right_ankle_roll_link" /&gt; | Configuration field | Sets link to "right_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1653 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1654 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1655 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1656 | lower="-0.44" | Configuration field | Sets lower to "-0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1657 | upper="0.44" | Configuration field | Sets upper to "0.44". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1658 | effort="17.2" | Configuration field | Sets effort to "17.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1659 | velocity="12.57" /&gt; | Configuration field | Sets velocity to "12.57" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1660 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1661 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1662 | &lt;link name="head_realsense_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1663 | &lt;joint name="head_realsense_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1664 | &lt;origin xyz="0.063961 -0.0115 0.108406" rpy="-1.71042267 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1665 | &lt;parent link="aahead_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1666 | &lt;child link="head_realsense_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1667 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1668 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-a1557b94fdfc8f"></a>

#### 10.215 Booster_T2/assets/booster_assets/robots/T1/T1_locomotion.urdf

- Package and format — · xml · mode depends on caller. 1350 lines.
- Role T1 locomotion — Robot descriptions, meshes and simulation assets.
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
  112      type="fixed">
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
  169      type="fixed">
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
  226      type="fixed">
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
  275      type="fixed">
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
  332      type="fixed">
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
  352          xyz="-0.000108 0.109573 0.000591"
  353          rpy="0 0 0" />
  354        <mass
  355          value="0.327214390850251" />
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
  389      type="fixed">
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
  446      type="fixed">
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
  495      type="fixed">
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
  552      type="fixed">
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
  572          xyz="-0.000108 -0.109573 0.000591"
  573          rpy="0 0 0" />
  574        <mass
  575          value="0.327214390850251" />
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
  609      type="fixed">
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
  666      type="fixed">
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
 1350  </robot>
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
| 112 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 169 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 226 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 275 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 332 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 352 | xyz="-0.000108 0.109573 0.000591" | Configuration field | Sets xyz to "-0.000108 0.109573 0.000591". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 355 | value="0.327214390850251" /&gt; | Configuration field | Sets value to "0.327214390850251" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 389 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 446 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 495 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 552 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 572 | xyz="-0.000108 -0.109573 0.000591" | Configuration field | Sets xyz to "-0.000108 -0.109573 0.000591". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 575 | value="0.327214390850251" /&gt; | Configuration field | Sets value to "0.327214390850251" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 609 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 666 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 1350 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-7f32f6e2cb28e1"></a>

#### 10.216 Booster_T2/assets/booster_assets/robots/T1/T1_locomotion.xml

- Package and format — · xml · mode depends on caller. 142 lines.
- Role T1 locomotion — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <mujoco model="T1">
    2      <compiler angle="radian" meshdir="meshes/" autolimits="true"/>
    3      <size njmax="500" nconmax="100" />
    4      <asset>
    5          <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/>
    6          <texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/>
    7          <material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/>
    8          <mesh name="Trunk" file="Trunk.STL" />
    9          <mesh name="H1" file="H1.STL" />
   10          <mesh name="H2" file="H2.STL" />
   11          <mesh name="AL1" file="AL1.STL" />
   12          <mesh name="AL2" file="AL2.STL" />
   13          <mesh name="AL3" file="AL3.STL" />
   14          <mesh name="left_hand_link" file="left_hand_link.STL" />
   15          <mesh name="AR1" file="AR1.STL" />
   16          <mesh name="AR2" file="AR2.STL" />
   17          <mesh name="AR3" file="AR3.STL" />
   18          <mesh name="right_hand_link" file="right_hand_link.STL" />
   19          <mesh name="Waist" file="Waist.STL" />
   20          <mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL" />
   21          <mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL" />
   22          <mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL" />
   23          <mesh name="Shank_Left" file="Shank_Left.STL" />
   24          <mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL" />
   25          <mesh name="left_foot_link" file="left_foot_link.STL" />
   26          <mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL" />
   27          <mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL" />
   28          <mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL" />
   29          <mesh name="Shank_Right" file="Shank_Right.STL" />
   30          <mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL" />
   31          <mesh name="right_foot_link" file="right_foot_link.STL" />
   32          <mesh name="Logo" file="Logo.STL"/>
   33      </asset>
   34      <worldbody>
   35          <light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" />
   36          <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   37          <geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/>
   38          <body name="trunk" pos="0 0 0.7">
   39              <inertial pos="0.054281 8.47449e-06 0.0893932" quat="0.999999 -0.000254757 -0.00132228 -0.000215148" mass="19.4304" diaginertia="0.502019 0.3531 0.207324" />
   40              <site name='imu' size='0.01' pos='0.0 0.0 0.0' />
   41              <joint type="free" />
   42              <geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/>
   43              <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Trunk" />
   44              <geom size="0.075 0.1 0.15" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0.0" />
   45              <geom pos="0.0625 0 0.243" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="H1" />
   46              <geom pos="0.0625 0 0.30485" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="H2" />
   47              <geom pos="0.0575 0.1063 0.219" quat="0.995004 0 0.0998334 0" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="AL1" />
   48              <geom pos="0.0575 0.1533 0.219" quat="0.776807 -0.621775 0.0779406 0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AL2" />
   49              <geom pos="0.0460173 0.16655 0.161096" quat="0.776807 -0.621775 0.0779406 0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AL3" />
   50              <geom pos="0.0175025 0.198766 0.0204279" quat="0.768092 -0.621729 -0.078312 -0.131739" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="left_hand_link" />
   51              <geom pos="0.0575 -0.1063 0.219" quat="0.995004 0 0.0998334 0" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="AR1" />
   52              <geom pos="0.0575 -0.1533 0.219" quat="0.776807 0.621775 0.0779406 -0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AR2" />
   53              <geom pos="0.0460173 -0.16655 0.161096" quat="0.776807 0.621775 0.0779406 -0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AR3" />
   54              <geom pos="0.0175025 -0.198766 0.0204279" quat="0.768092 0.621729 -0.078312 0.131739" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="right_hand_link" />
   55              <geom pos="0.0625 0 -0.1155" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Waist" />
   56              <body name="left_hip_pitch_link" pos="0.0625 0.106 -0.1155">
   57                  <inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327" />
   58                  <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-2.967 2.191"  armature="0.0523908"/>
   59                  <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Hip_Pitch_Left" />
   60                  <body name="left_hip_roll_link" pos="0 0 -0.02">
   61                      <inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712" />
   62                      <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.363 1.536"  armature="0.0478125"/>
   63                      <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Roll_Left" />
   64                      <body name="left_hip_yaw_link" pos="0 0 -0.081854">
   65                          <inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215" />
   66                          <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" limited="true" range="-1.076 1.062"  armature="0.0478125"/>
   67                          <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Yaw_Left" />
   68                          <geom size="0.05 0.08" type="cylinder" rgba="0.4 0.4 0.4 0.0" />
   69                          <body name="left_knee_pitch_link" pos="-0.014 0 -0.134">
   70                              <inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844" />
   71                              <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="0 2.145"  armature="0.0636012"/>
   72                              <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Shank_Left" />
   73                              <geom size="0.05 0.075" pos="0 0 -0.12" type="cylinder" rgba="0.4 0.4 0.4 0.0" />
   74                              <body name="left_ankle_pitch_link" pos="0 0 -0.28">
   75                                  <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05" />
   76                                  <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-0.87 0.35"  armature="0.0679104"/>
   77                                  <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 0.0" mesh="Ankle_Cross_Left" />
   78                                  <body name="left_ankle_roll_link" pos="0 0.00025 -0.012">
   79                                      <inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539" />
   80                                      <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.44 0.44"  armature="0.02037312"/>
   81                                      <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="left_foot_link" />
   82                                      <geom size="0.1115 0.05 0.015" pos="0.01 0 -0.015" type="box" rgba="0.4 0.4 0.4 0.0" />
   83                                  </body>
   84                              </body>
   85                          </body>
   86                      </body>
   87                  </body>
   88              </body>
   89              <body name="right_hip_pitch_link" pos="0.0625 -0.106 -0.1155">
   90                  <inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928" />
   91                  <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-2.967 2.191"  armature="0.0523908"/>
   92                  <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Hip_Pitch_Right" />
   93                  <body name="right_hip_roll_link" pos="0 0 -0.02">
   94                      <inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712" />
   95                      <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-1.536 0.363"  armature="0.0478125"/>
   96                      <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Roll_Right" />
   97                      <body name="right_hip_yaw_link" pos="0 0 -0.081854">
   98                          <inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389" />
   99                          <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" limited="true" range="-1.076 1.062"  armature="0.0478125"/>
  100                          <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Yaw_Right" />
  101                          <geom size="0.05 0.08" type="cylinder" rgba="0.4 0.4 0.4 0.0" />
  102                          <body name="right_knee_pitch_link" pos="-0.014 0 -0.134">
  103                              <inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589" />
  104                              <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="0 2.145"  armature="0.0636012"/>
  105                              <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Shank_Right" />
  106                              <geom size="0.05 0.075" pos="0 0 -0.12" type="cylinder" rgba="0.4 0.4 0.4 0.0" />
  107                              <body name="right_ankle_pitch_link" pos="0 0 -0.28">
  108                                  <inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05" />
  109                                  <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-0.87 0.35"  armature="0.0679104"/>
  110                                  <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Ankle_Cross_Right" />
  111                                  <body name="right_ankle_roll_link" pos="0 -0.00025 -0.012">
  112                                      <inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539" />
  113                                      <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.44 0.44"  armature="0.02037312"/>
  114                                      <geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="right_foot_link" />
  115                                      <geom size="0.1115 0.05 0.015" pos="0.01 0 -0.015" type="box" rgba="0.4 0.4 0.4 0.0" />
  116                                  </body>
  117                              </body>
  118                          </body>
  119                      </body>
  120                  </body>
  121              </body>
  122          </body>
  123      </worldbody>
  124      <actuator>
  125      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/>
  126      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/>
  127      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/>
  128      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/>
  129      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" forcerange="-73.1 73.1"/>
  130      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" forcerange="-17.2 17.2"/>
  131      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/>
  132      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/>
  133      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/>
  134      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/>
  135      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" forcerange="-73.1 73.1"/>
  136      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" forcerange="-17.2 17.2"/>
  137          </actuator>
  138      <sensor>
  139          <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  140          <gyro name="angular-velocity" site="imu" noise="0.005" />
  141      </sensor>
  142  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;mujoco model="T1"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 2 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 3 | &lt;size njmax="500" nconmax="100" /&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 4 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 5 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 6 | &lt;texture name="texplane" type="2d" builtin="checker" rgb1=".2 .3 .4" rgb2=".1 0.15 0.2" width="512" height="512" mark="cross" markrgb=".8 .8 .8"/&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 7 | &lt;material name="matplane" reflectance="0.3" texture="texplane" texrepeat="1 1" texuniform="true"/&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 8 | &lt;mesh name="Trunk" file="Trunk.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 9 | &lt;mesh name="H1" file="H1.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 10 | &lt;mesh name="H2" file="H2.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 11 | &lt;mesh name="AL1" file="AL1.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 12 | &lt;mesh name="AL2" file="AL2.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 13 | &lt;mesh name="AL3" file="AL3.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 14 | &lt;mesh name="left_hand_link" file="left_hand_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 15 | &lt;mesh name="AR1" file="AR1.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="AR2" file="AR2.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="AR3" file="AR3.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="right_hand_link" file="right_hand_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="Waist" file="Waist.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="Hip_Pitch_Left" file="Hip_Pitch_Left.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="Hip_Roll_Left" file="Hip_Roll_Left.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="Hip_Yaw_Left" file="Hip_Yaw_Left.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="Shank_Left" file="Shank_Left.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="Ankle_Cross_Left" file="Ankle_Cross_Left.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="left_foot_link" file="left_foot_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="Hip_Pitch_Right" file="Hip_Pitch_Right.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="Hip_Roll_Right" file="Hip_Roll_Right.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="Hip_Yaw_Right" file="Hip_Yaw_Right.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="Shank_Right" file="Shank_Right.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="Ankle_Cross_Right" file="Ankle_Cross_Right.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="right_foot_link" file="right_foot_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="Logo" file="Logo.STL"/&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 34 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 35 | &lt;light directional="true" diffuse=".4 .4 .4" specular="0.1 0.1 0.1" pos="0 0 5.0" dir="0 0 -1" castshadow="false" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 36 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 37 | &lt;geom name="ground" type="plane" pos="0 0 0" size="0 0 1" material="matplane" condim="1"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 38 | &lt;body name="trunk" pos="0 0 0.7"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 39 | &lt;inertial pos="0.054281 8.47449e-06 0.0893932" quat="0.999999 -0.000254757 -0.00132228 -0.000215148" mass="19.4304" diaginertia="0.502019 0.3531 0.207324" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 40 | &lt;site name='imu' size='0.01' pos='0.0 0.0 0.0' /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 41 | &lt;joint type="free" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 42 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" density="0" rgba="0.1 0.1 0.1 1" mesh="Logo"/&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 43 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Trunk" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 44 | &lt;geom size="0.075 0.1 0.15" pos="0.06 0 0.12" type="box" rgba="0.76 0.76 0.76 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 45 | &lt;geom pos="0.0625 0 0.243" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="H1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 46 | &lt;geom pos="0.0625 0 0.30485" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="H2" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 47 | &lt;geom pos="0.0575 0.1063 0.219" quat="0.995004 0 0.0998334 0" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="AL1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 48 | &lt;geom pos="0.0575 0.1533 0.219" quat="0.776807 -0.621775 0.0779406 0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AL2" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 49 | &lt;geom pos="0.0460173 0.16655 0.161096" quat="0.776807 -0.621775 0.0779406 0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AL3" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 50 | &lt;geom pos="0.0175025 0.198766 0.0204279" quat="0.768092 -0.621729 -0.078312 -0.131739" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="left_hand_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 51 | &lt;geom pos="0.0575 -0.1063 0.219" quat="0.995004 0 0.0998334 0" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="AR1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 52 | &lt;geom pos="0.0575 -0.1533 0.219" quat="0.776807 0.621775 0.0779406 -0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AR2" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 53 | &lt;geom pos="0.0460173 -0.16655 0.161096" quat="0.776807 0.621775 0.0779406 -0.0623856" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="AR3" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 54 | &lt;geom pos="0.0175025 -0.198766 0.0204279" quat="0.768092 0.621729 -0.078312 0.131739" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="right_hand_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 55 | &lt;geom pos="0.0625 0 -0.1155" type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Waist" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 56 | &lt;body name="left_hip_pitch_link" pos="0.0625 0.106 -0.1155"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 57 | &lt;inertial pos="0.000534 -0.007296 -0.018083" quat="0.975141 0.2211 0.0145808 0.0017406" mass="1.021" diaginertia="0.00180547 0.00145926 0.00125327" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 58 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-2.967 2.191"  armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 59 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Hip_Pitch_Left" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 60 | &lt;body name="left_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 61 | &lt;inertial pos="0.001101 2.4e-05 -0.05375" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 62 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.363 1.536"  armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 63 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Roll_Left" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 64 | &lt;body name="left_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 65 | &lt;inertial pos="-0.007233 0.000206 -0.089184" quat="0.696808 -0.033953 -0.0315708 0.715758" mass="2.166" diaginertia="0.0257334 0.0253024 0.00259215" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 66 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" limited="true" range="-1.076 1.062"  armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 67 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Yaw_Left" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 68 | &lt;geom size="0.05 0.08" type="cylinder" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 69 | &lt;body name="left_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 70 | &lt;inertial pos="-0.006012 0.000259 -0.124318" quat="0.997573 0.00144024 -0.023949 0.0653706" mass="1.82" diaginertia="0.0346951 0.0345375 0.00185844" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 71 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="0 2.145"  armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 72 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Shank_Left" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 73 | &lt;geom size="0.05 0.075" pos="0 0 -0.12" type="cylinder" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 74 | &lt;body name="left_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 75 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 76 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-0.87 0.35"  armature="0.0679104"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 77 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 0.0" mesh="Ankle_Cross_Left" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 78 | &lt;body name="left_ankle_roll_link" pos="0 0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 79 | &lt;inertial pos="-0.000249 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 80 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.44 0.44"  armature="0.02037312"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 81 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="left_foot_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 82 | &lt;geom size="0.1115 0.05 0.015" pos="0.01 0 -0.015" type="box" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 83 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 84 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 85 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 86 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 87 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 88 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 89 | &lt;body name="right_hip_pitch_link" pos="0.0625 -0.106 -0.1155"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 90 | &lt;inertial pos="0.000534 0.007514 -0.018082" quat="0.973446 -0.228403 0.0147148 -0.00419349" mass="1.021" diaginertia="0.00180552 0.0014632 0.00124928" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 91 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-2.967 2.191"  armature="0.0523908"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 92 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.76 0.76 0.76 1.0" mesh="Hip_Pitch_Right" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 93 | &lt;body name="right_hip_roll_link" pos="0 0 -0.02"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 94 | &lt;inertial pos="0.001099 2.4e-05 -0.053748" quat="0.707081 -0.00599604 -0.00599604 0.707081" mass="0.385" diaginertia="0.001743 0.00151729 0.000514712" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 95 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-1.536 0.363"  armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 96 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Roll_Right" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 97 | &lt;body name="right_hip_yaw_link" pos="0 0 -0.081854"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 98 | &lt;inertial pos="-0.007191 -0.000149 -0.08922" quat="0.714468 -0.0315638 -0.0336391 0.698146" mass="2.17" diaginertia="0.0257623 0.0253298 0.00259389" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 99 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" limited="true" range="-1.076 1.062"  armature="0.0478125"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 100 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Hip_Yaw_Right" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 101 | &lt;geom size="0.05 0.08" type="cylinder" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 102 | &lt;body name="right_knee_pitch_link" pos="-0.014 0 -0.134"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 103 | &lt;inertial pos="-0.005741 -0.000541 -0.122602" quat="0.99926 -0.000580963 -0.023461 -0.0304754" mass="1.82" diaginertia="0.0351717 0.0349574 0.00196589" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 104 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="0 2.145"  armature="0.0636012"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 105 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Shank_Right" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 106 | &lt;geom size="0.05 0.075" pos="0 0 -0.12" type="cylinder" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 107 | &lt;body name="right_ankle_pitch_link" pos="0 0 -0.28"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 108 | &lt;inertial pos="-0.003722 0 -0.007981" quat="0.443136 0.551027 0.551027 0.443136" mass="0.073" diaginertia="2.9e-05 2.56589e-05 1.13411e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 109 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" limited="true" range="-0.87 0.35"  armature="0.0679104"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 110 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="Ankle_Cross_Right" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 111 | &lt;body name="right_ankle_roll_link" pos="0 -0.00025 -0.012"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 112 | &lt;inertial pos="-0.000248 0 -0.00914" quat="0 0.651138 0 0.75896" mass="0.685" diaginertia="0.00269361 0.002385 0.00171539" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 113 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" limited="true" range="-0.44 0.44"  armature="0.02037312"/&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 114 | &lt;geom type="mesh" contype="0" conaffinity="0" group="1" rgba="0.4 0.4 0.4 1.0" mesh="right_foot_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 115 | &lt;geom size="0.1115 0.05 0.015" pos="0.01 0 -0.015" type="box" rgba="0.4 0.4 0.4 0.0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 116 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 117 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 118 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 119 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 120 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 121 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 122 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 123 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 124 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 125 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 126 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 127 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 128 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 129 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" forcerange="-73.1 73.1"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 130 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" forcerange="-17.2 17.2"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 131 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" forcerange="-98.8 98.8"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 132 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 133 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" forcerange="-68.0 68.0"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 134 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" forcerange="-130.5 130.5"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 135 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" forcerange="-73.1 73.1"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 136 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" forcerange="-17.2 17.2"/&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 137 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 138 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 139 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 140 | &lt;gyro name="angular-velocity" site="imu" noise="0.005" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 141 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 142 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

