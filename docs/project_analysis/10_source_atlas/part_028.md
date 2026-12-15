# Source atlas · Part 28

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_027.md) · [Next part](part_029.md)

<a id="f-db77a0f8011db1"></a>

#### 10.217 Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.urdf

- Package and format — · xml · mode depends on caller. 1825 lines.
- Role T2 31dof — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0" encoding="utf-8"?>
    2  <robot
    3    name="T2_31dof">
    4  
    5    <!-- <mujoco>
    6      <compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/>
    7    </mujoco> 
    8    <link name="world"/>
    9    <joint name="world_joint" type="floating">
   10      <origin xyz="0 0 0"/>
   11      <parent link="world"/>
   12      <child link="trunk"/>
   13    </joint> -->
   14  
   15    <link
   16      name="trunk">
   17      <inertial>
   18        <origin
   19          xyz="0.050015 -0.000463 0.074569"
   20          rpy="0 0 0" />
   21        <mass
   22          value="9.7137" />
   23        <inertia
   24          ixx="0.091673"
   25          ixy="-0.000209"
   26          ixz="0.000530"
   27          iyy="0.066071"
   28          iyz="0.000236"
   29          izz="0.044502" />
   30      </inertial>
   31      <visual>
   32        <origin
   33          xyz="0 0 0"
   34          rpy="0 0 0" />
   35        <geometry>
   36          <mesh
   37            filename="meshes/trunk.STL" />
   38        </geometry>
   39        <material
   40          name="">
   41          <color
   42            rgba="0.847 0.847 0.847 1" />
   43        </material>
   44      </visual>
   45      <collision>
   46        <origin
   47          xyz="0.06 0 0.09"
   48          rpy="0 0 0" />
   49        <geometry>
   50          <box
   51            size="0.16 0.2 0.25" />
   52        </geometry>
   53      </collision>
   54    </link>
   55    <link
   56      name="head_yaw_link">
   57      <inertial>
   58        <origin
   59          xyz="-0.000027 -0.002413 0.075111"
   60          rpy="0 0 0" />
   61        <mass
   62          value="0.57676" />
   63        <inertia
   64          ixx="0.000682"
   65          ixy="-0.000001"
   66          ixz="-0.000001"
   67          iyy="0.000663"
   68          iyz="-0.0000116"
   69          izz="0.000330" />
   70      </inertial>
   71      <visual>
   72        <origin
   73          xyz="0 0 0"
   74          rpy="0 0 0" />
   75        <geometry>
   76          <mesh
   77            filename="meshes/head_yaw_link.STL" />
   78        </geometry>
   79        <material
   80          name="">
   81          <color
   82            rgba="0.847 0.847 0.847 1" />
   83        </material>
   84      </visual>
   85    </link>
   86    <joint
   87      name="aa_head_yaw_joint"
   88      type="revolute">
   89      <origin
   90        xyz="0.0537 0 0.2174"
   91        rpy="0 0 0" />
   92      <parent
   93        link="trunk" />
   94      <child
   95        link="head_yaw_link" />
   96      <axis
   97        xyz="0 0 1" />
   98      <limit
   99        lower="-1.099557429"
  100        upper="1.099557429"
  101        effort="22"
  102        velocity="18.53539666" />
  103    </joint>
  104    <link
  105      name="head_pitch_link">
  106      <inertial>
  107        <origin
  108          xyz="0.030031 0.000746 0.054589"
  109          rpy="0 0 0" />
  110        <mass
  111          value="0.98608" />
  112        <inertia
  113          ixx="0.004503"
  114          ixy="0.000070"
  115          ixz="0.000093"
  116          iyy="0.005049"
  117          iyz="0.000081"
  118          izz="0.004552" />
  119      </inertial>
  120      <visual>
  121        <origin
  122          xyz="0 0 0"
  123          rpy="0 0 0" />
  124        <geometry>
  125          <mesh
  126            filename="meshes/head_pitch_link.STL" />
  127        </geometry>
  128        <material
  129          name="">
  130          <color
  131            rgba="0.847 0.847 0.847 1" />
  132        </material>
  133      </visual>
  134      <collision>
  135        <origin
  136          xyz="0 0 0"
  137          rpy="0 0 0" />
  138        <geometry>
  139          <mesh
  140            filename="meshes/head_pitch_link_collision.STL" />
  141        </geometry>
  142      </collision>
  143    </link>
  144    <joint
  145      name="head_pitch_joint"
  146      type="revolute">
  147      <origin
  148        xyz="0 0 0.08506"
  149        rpy="0 0 0" />
  150      <parent
  151        link="head_yaw_link" />
  152      <child
  153        link="head_pitch_link" />
  154      <axis
  155        xyz="0 1 0" />
  156      <limit
  157        lower="-0.314159265"
  158        upper="0.401425728"
  159        effort="22"
  160        velocity="18.53539666" />
  161    </joint>
  162    <link
  163      name="left_shoulder_pitch_link">
  164      <inertial>
  165        <origin
  166          xyz="0.011491 0.046750 -0.010016"
  167          rpy="0 0 0" />
  168        <mass
  169          value="0.827" />
  170        <inertia
  171          ixx="0.000548"
  172          ixy="0.000021"
  173          ixz="-0.000003"
  174          iyy="0.000500"
  175          iyz="-0.000024"
  176          izz="0.000548" />
  177      </inertial>
  178      <visual>
  179        <origin
  180          xyz="0 0 0"
  181          rpy="0 0 0" />
  182        <geometry>
  183          <mesh
  184            filename="meshes/left_shoulder_pitch_link.STL" />
  185        </geometry>
  186        <material
  187          name="">
  188          <color
  189            rgba="0.847 0.847 0.847 1" />
  190        </material>
  191      </visual>
  192    </link>
  193    <joint
  194      name="left_shoulder_pitch_joint"
  195      type="revolute">
  196      <origin
  197        xyz="0.0615 0.11422 0.16458"
  198        rpy="0.13963 0 0" />
  199      <parent
  200        link="trunk" />
  201      <child
  202        link="left_shoulder_pitch_link" />
  203      <axis
  204        xyz="0 1 0" />
  205      <limit
  206        lower="-3.019419606"
  207        upper="1.710422667"
  208        effort="74"
  209        velocity="23.45722515" />
  210    </joint>
  211    <link
  212      name="left_shoulder_roll_link">
  213      <inertial>
  214        <origin
  215          xyz="0.010335 0.072674 0.000074"
  216          rpy="0 0 0" />
  217        <mass
  218          value="0.8301" />
  219        <inertia
  220          ixx="0.001117"
  221          ixy="-0.000151"
  222          ixz="-0.000002"
  223          iyy="0.000678"
  224          iyz="-0.000001"
  225          izz="0.001213" />
  226      </inertial>
  227      <visual>
  228        <origin
  229          xyz="0 0 0"
  230          rpy="0 0 0" />
  231        <geometry>
  232          <mesh
  233            filename="meshes/left_shoulder_roll_link.STL" />
  234        </geometry>
  235        <material
  236          name="">
  237          <color
  238            rgba="0.847 0.847 0.847 1" />
  239        </material>
  240      </visual>
  241    </link>
  242    <joint
  243      name="left_shoulder_roll_joint"
  244      type="revolute">
  245      <origin
  246        xyz="0 0.04926 -0.0107"
  247        rpy="-0.13963 0 0" />
  248      <parent
  249        link="left_shoulder_pitch_link" />
  250      <child
  251        link="left_shoulder_roll_link" />
  252      <axis
  253        xyz="1 0 0" />
  254      <limit
  255        lower="-1.518436449"
  256        upper="1.518436449"
  257        effort="60"
  258        velocity="23.77138441" />
  259    </joint>
  260    <link
  261      name="left_elbow_pitch_link">
  262      <inertial>
  263        <origin
  264          xyz="0.006651 0.089887 0.003695"
  265          rpy="0 0 0" />
  266        <mass
  267          value="0.95" />
  268        <inertia
  269          ixx="0.001777"
  270          ixy="-0.000017"
  271          ixz="-0.000010"
  272          iyy="0.000580"
  273          iyz="0.000064"
  274          izz="0.001738" />
  275      </inertial>
  276      <visual>
  277        <origin
  278          xyz="0 0 0"
  279          rpy="0 0 0" />
  280        <geometry>
  281          <mesh
  282            filename="meshes/left_elbow_pitch_link.STL" />
  283        </geometry>
  284        <material
  285          name="">
  286          <color
  287            rgba="0.847 0.847 0.847 1" />
  288        </material>
  289      </visual>
  290      <collision>
  291        <origin
  292          xyz="0 -0.04 0"
  293          rpy="1.5707963267948966 0 0" />
  294        <geometry>
  295          <cylinder
  296            radius="0.04"
  297            length="0.15" />
  298        </geometry>
  299      </collision>
  300    </link>
  301    <joint
  302      name="left_elbow_pitch_joint"
  303      type="revolute">
  304      <origin
  305        xyz="0.00662 0.1084 0"
  306        rpy="0 0 0" />
  307      <parent
  308        link="left_shoulder_roll_link" />
  309      <child
  310        link="left_elbow_pitch_link" />
  311      <axis
  312        xyz="0 1 0" />
  313      <limit
  314        lower="-2.059488517"
  315        upper="2.059488517"
  316        effort="60"
  317        velocity="23.77138441" />
  318    </joint>
  319    <link
  320      name="left_elbow_yaw_link">
  321      <inertial>
  322        <origin
  323          xyz="-0.001380 0.061499 0.004207"
  324          rpy="0 0 0" />
  325        <mass
  326          value="0.51398" />
  327        <inertia
  328          ixx="0.000702"
  329          ixy="0.000004"
  330          ixz="0.000001"
  331          iyy="0.000364"
  332          iyz="-0.000110"
  333          izz="0.000646" />
  334      </inertial>
  335      <visual>
  336        <origin
  337          xyz="0 0 0"
  338          rpy="0 0 0" />
  339        <geometry>
  340          <mesh
  341            filename="meshes/left_elbow_yaw_link.STL" />
  342        </geometry>
  343        <material
  344          name="">
  345          <color
  346            rgba="0.847 0.847 0.847 1" />
  347        </material>
  348      </visual>
  349      <collision>
  350        <origin
  351          xyz="0 0 0"
  352          rpy="0 0 0" />
  353        <geometry>
  354          <cylinder
  355            radius="0.035"
  356            length="0.08" />
  357        </geometry>
  358      </collision>
  359    </link>
  360    <joint
  361      name="left_elbow_yaw_joint"
  362      type="revolute">
  363      <origin
  364        xyz="0.0059 0.109 0"
  365        rpy="0 0 0" />
  366      <parent
  367        link="left_elbow_pitch_link" />
  368      <child
  369        link="left_elbow_yaw_link" />
  370      <axis
  371        xyz="0 0 1" />
  372      <limit
  373        lower="-2.103121749"
  374        upper="0.0"
  375        effort="60"
  376        velocity="23.77138441" />
  377    </joint>
  378    <link
  379      name="left_wrist_pitch_link">
  380      <inertial>
  381        <origin
  382          xyz="-0.000019 0.047083 0.001560"
  383          rpy="0 0 0" />
  384        <mass
  385          value="0.58371" />
  386        <inertia
  387          ixx="0.000669"
  388          ixy="0.000000"
  389          ixz="0.000000"
  390          iyy="0.000433"
  391          iyz="-0.000007"
  392          izz="0.000593" />
  393      </inertial>
  394      <visual>
  395        <origin
  396          xyz="0 0 0"
  397          rpy="0 0 0" />
  398        <geometry>
  399          <mesh
  400            filename="meshes/left_wrist_pitch_link.STL" />
  401        </geometry>
  402        <material
  403          name="">
  404          <color
  405            rgba="0.847 0.847 0.847 1" />
  406        </material>
  407      </visual>
  408      <collision>
  409        <origin
  410          xyz="0 0 0"
  411          rpy="1.5707963267948966 0 0" />
  412        <geometry>
  413          <cylinder
  414            radius="0.035"
  415            length="0.10" />
  416        </geometry>
  417      </collision>
  418    </link>
  419    <joint
  420      name="left_wrist_pitch_joint"
  421      type="revolute">
  422      <origin
  423        xyz="-0.00092228 0.094 0"
  424        rpy="0 0 0" />
  425      <parent
  426        link="left_elbow_yaw_link" />
  427      <child
  428        link="left_wrist_pitch_link" />
  429      <axis
  430        xyz="0 1 0" />
  431      <limit
  432        lower="-2.059488517"
  433        upper="2.059488517"
  434        effort="22"
  435        velocity="18.53539666" />
  436    </joint>
  437    <link
  438      name="left_wrist_yaw_link">
  439      <inertial>
  440        <origin
  441          xyz="0.004067 -0.001319 0.000413"
  442          rpy="0 0 0" />
  443        <mass
  444          value="0.35861" />
  445        <inertia
  446          ixx="0.000232"
  447          ixy="0.000001"
  448          ixz="-0.000001"
  449          iyy="0.000237"
  450          iyz="-0.000004"
  451          izz="0.000237" />
  452      </inertial>
  453      <visual>
  454        <origin
  455          xyz="0 0 0"
  456          rpy="0 0 0" />
  457        <geometry>
  458          <mesh
  459            filename="meshes/left_wrist_yaw_link.STL" />
  460        </geometry>
  461        <material
  462          name="">
  463          <color
  464            rgba="0.847 0.847 0.847 1" />
  465        </material>
  466      </visual>
  467    </link>
  468    <joint
  469      name="left_wrist_yaw_joint"
  470      type="revolute">
  471      <origin
  472        xyz="0 0.118 0"
  473        rpy="0 0 0" />
  474      <parent
  475        link="left_wrist_pitch_link" />
  476      <child
  477        link="left_wrist_yaw_link" />
  478      <axis
  479        xyz="0 0 1" />
  480      <limit
  481        lower="-0.748746249"
  482        upper="0.678933079"
  483        effort="22"
  484        velocity="18.53539666" />
  485    </joint>
  486    <link
  487      name="left_wrist_roll_link">
  488      <inertial>
  489        <origin
  490          xyz="0.004576 0.075222 -0.003233"
  491          rpy="0 0 0" />
  492        <mass
  493          value="0.42548" />
  494        <inertia
  495          ixx="0.000900"
  496          ixy="-0.000052"
  497          ixz="-0.000010"
  498          iyy="0.000303"
  499          iyz="-0.000055"
  500          izz="0.001013" />
  501      </inertial>
  502      <visual>
  503        <origin
  504          xyz="0 0 0"
  505          rpy="0 0 0" />
  506        <geometry>
  507          <mesh
  508            filename="meshes/left_wrist_roll_link_with_hand.STL" />
  509        </geometry>
  510        <material
  511          name="">
  512          <color
  513            rgba="0.847 0.847 0.847 1" />
  514        </material>
  515      </visual>
  516      <collision>
  517        <origin
  518          xyz="0 0 0"
  519          rpy="0 0 0" />
  520        <geometry>
  521          <mesh
  522            filename="meshes/left_wrist_roll_link_collision.STL" />
  523        </geometry>
  524      </collision>
  525    </link>
  526    <joint
  527      name="left_wrist_roll_joint"
  528      type="revolute">
  529      <origin
  530        xyz="0 0 0"
  531        rpy="0 0 0" />
  532      <parent
  533        link="left_wrist_yaw_link" />
  534      <child
  535        link="left_wrist_roll_link" />
  536      <axis
  537        xyz="1 0 0" />
  538      <limit
  539        lower="-1.361356817"
  540        upper="0.925024504"
  541        effort="22"
  542        velocity="18.53539666" />
  543    </joint>
  544    <link
  545      name="right_shoulder_pitch_link">
  546      <inertial>
  547        <origin
  548          xyz="0.011491 -0.046750 -0.010016"
  549          rpy="0 0 0" />
  550        <mass
  551          value="0.827" />
  552        <inertia
  553          ixx="0.000548"
  554          ixy="-0.000021"
  555          ixz="-0.000003"
  556          iyy="0.000500"
  557          iyz="0.000024"
  558          izz="0.000548" />
  559      </inertial>
  560      <visual>
  561        <origin
  562          xyz="0 0 0"
  563          rpy="0 0 0" />
  564        <geometry>
  565          <mesh
  566            filename="meshes/right_shoulder_pitch_link.STL" />
  567        </geometry>
  568        <material
  569          name="">
  570          <color
  571            rgba="0.847 0.847 0.847 1" />
  572        </material>
  573      </visual>
  574    </link>
  575    <joint
  576      name="right_shoulder_pitch_joint"
  577      type="revolute">
  578      <origin
  579        xyz="0.0615 -0.11422 0.16458"
  580        rpy="-0.13963 0 0" />
  581      <parent
  582        link="trunk" />
  583      <child
  584        link="right_shoulder_pitch_link" />
  585      <axis
  586        xyz="0 1 0" />
  587      <limit
  588        lower="-3.019419606"
  589        upper="1.710422667"
  590        effort="74"
  591        velocity="23.45722515" />
  592    </joint>
  593    <link
  594      name="right_shoulder_roll_link">
  595      <inertial>
  596        <origin
  597          xyz="0.010335 -0.072674 0.000074"
  598          rpy="0 0 0" />
  599        <mass
  600          value="0.8301" />
  601        <inertia
  602          ixx="0.001117"
  603          ixy="0.000151"
  604          ixz="-0.000002"
  605          iyy="0.000678"
  606          iyz="0.000001"
  607          izz="0.001213" />
  608      </inertial>
  609      <visual>
  610        <origin
  611          xyz="0 0 0"
  612          rpy="0 0 0" />
  613        <geometry>
  614          <mesh
  615            filename="meshes/right_shoulder_roll_link.STL" />
  616        </geometry>
  617        <material
  618          name="">
  619          <color
  620            rgba="0.847 0.847 0.847 1" />
  621        </material>
  622      </visual>
  623    </link>
  624    <joint
  625      name="right_shoulder_roll_joint"
  626      type="revolute">
  627      <origin
  628        xyz="0 -0.04926 -0.0107"
  629        rpy="0.13963 0 0" />
  630      <parent
  631        link="right_shoulder_pitch_link" />
  632      <child
  633        link="right_shoulder_roll_link" />
  634      <axis
  635        xyz="1 0 0" />
  636      <limit
  637        lower="-1.518436449"
  638        upper="1.518436449"
  639        effort="60"
  640        velocity="23.77138441" />
  641    </joint>
  642    <link
  643      name="right_elbow_pitch_link">
  644      <inertial>
  645        <origin
  646          xyz="0.006651 -0.089887 0.003695"
  647          rpy="0 0 0" />
  648        <mass
  649          value="0.95" />
  650        <inertia
  651          ixx="0.001777"
  652          ixy="0.000017"
  653          ixz="-0.000010"
  654          iyy="0.000580"
  655          iyz="-0.000064"
  656          izz="0.001738" />
  657      </inertial>
  658      <visual>
  659        <origin
  660          xyz="0 0 0"
  661          rpy="0 0 0" />
  662        <geometry>
  663          <mesh
  664            filename="meshes/right_elbow_pitch_link.STL" />
  665        </geometry>
  666        <material
  667          name="">
  668          <color
  669            rgba="0.847 0.847 0.847 1" />
  670        </material>
  671      </visual>
  672      <collision>
  673        <origin
  674          xyz="0 0.04 0"
  675          rpy="1.5707963267948966 0 0" />
  676        <geometry>
  677          <cylinder
  678            radius="0.04"
  679            length="0.15" />
  680        </geometry>
  681      </collision>
  682    </link>
  683    <joint
  684      name="right_elbow_pitch_joint"
  685      type="revolute">
  686      <origin
  687        xyz="0.00662 -0.1084 0"
  688        rpy="0 0 0" />
  689      <parent
  690        link="right_shoulder_roll_link" />
  691      <child
  692        link="right_elbow_pitch_link" />
  693      <axis
  694        xyz="0 1 0" />
  695      <limit
  696        lower="-2.059488517"
  697        upper="2.059488517"
  698        effort="60"
  699        velocity="23.77138441" />
  700    </joint>
  701    <link
  702      name="right_elbow_yaw_link">
  703      <inertial>
  704        <origin
  705          xyz="-0.001380 -0.061499 0.004207"
  706          rpy="0 0 0" />
  707        <mass
  708          value="0.51398" />
  709        <inertia
  710          ixx="0.000702"
  711          ixy="-0.000004"
  712          ixz="0.000001"
  713          iyy="0.000364"
  714          iyz="0.000110"
  715          izz="0.000646" />
  716      </inertial>
  717      <visual>
  718        <origin
  719          xyz="0 0 0"
  720          rpy="0 0 0" />
  721        <geometry>
  722          <mesh
  723            filename="meshes/right_elbow_yaw_link.STL" />
  724        </geometry>
  725        <material
  726          name="">
  727          <color
  728            rgba="0.847 0.847 0.847 1" />
  729        </material>
  730      </visual>
  731      <collision>
  732        <origin
  733          xyz="0 0 0"
  734          rpy="0 0 0" />
  735        <geometry>
  736          <cylinder
  737            radius="0.035"
  738            length="0.08" />
  739        </geometry>
  740      </collision>
  741    </link>
  742    <joint
  743      name="right_elbow_yaw_joint"
  744      type="revolute">
  745      <origin
  746        xyz="0.0059 -0.109 0"
  747        rpy="0 0 0" />
  748      <parent
  749        link="right_elbow_pitch_link" />
  750      <child
  751        link="right_elbow_yaw_link" />
  752      <axis
  753        xyz="0 0 1" />
  754      <limit
  755        lower="0.0"
  756        upper="2.103121749"
  757        effort="60"
  758        velocity="23.77138441" />
  759    </joint>
  760    <link
  761      name="right_wrist_pitch_link">
  762      <inertial>
  763        <origin
  764          xyz="-0.000019 -0.047083 0.001560"
  765          rpy="0 0 0" />
  766        <mass
  767          value="0.58371" />
  768        <inertia
  769          ixx="0.000669"
  770          ixy="-0.000000"
  771          ixz="0.000000"
  772          iyy="0.000433"
  773          iyz="0.000007"
  774          izz="0.000593" />
  775      </inertial>
  776      <visual>
  777        <origin
  778          xyz="0 0 0"
  779          rpy="0 0 0" />
  780        <geometry>
  781          <mesh
  782            filename="meshes/right_wrist_pitch_link.STL" />
  783        </geometry>
  784        <material
  785          name="">
  786          <color
  787            rgba="0.847 0.847 0.847 1" />
  788        </material>
  789      </visual>
  790      <collision>
  791        <origin
  792          xyz="0 0 0"
  793          rpy="1.5707963267948966 0 0" />
  794        <geometry>
  795          <cylinder
  796            radius="0.035"
  797            length="0.10" />
  798        </geometry>
  799      </collision>
  800    </link>
  801    <joint
  802      name="right_wrist_pitch_joint"
  803      type="revolute">
  804      <origin
  805        xyz="-0.00092228 -0.094 0"
  806        rpy="0 0 0" />
  807      <parent
  808        link="right_elbow_yaw_link" />
  809      <child
  810        link="right_wrist_pitch_link" />
  811      <axis
  812        xyz="0 1 0" />
  813      <limit
  814        lower="-2.059488517"
  815        upper="2.059488517"
  816        effort="22"
  817        velocity="18.53539666" />
  818    </joint>
  819    <link
  820      name="right_wrist_yaw_link">
  821      <inertial>
  822        <origin
  823          xyz="0.004067 0.001319 0.000413"
  824          rpy="0 0 0" />
  825        <mass
  826          value="0.35861" />
  827        <inertia
  828          ixx="0.000232"
  829          ixy="-0.000001"
  830          ixz="-0.000001"
  831          iyy="0.000237"
  832          iyz="0.000004"
  833          izz="0.000237" />
  834      </inertial>
  835      <visual>
  836        <origin
  837          xyz="0 0 0"
  838          rpy="0 0 0" />
  839        <geometry>
  840          <mesh
  841            filename="meshes/right_wrist_yaw_link.STL" />
  842        </geometry>
  843        <material
  844          name="">
  845          <color
  846            rgba="0.847 0.847 0.847 1" />
  847        </material>
  848      </visual>
  849    </link>
  850    <joint
  851      name="right_wrist_yaw_joint"
  852      type="revolute">
  853      <origin
  854        xyz="0 -0.118 0"
  855        rpy="0 0 0" />
  856      <parent
  857        link="right_wrist_pitch_link" />
  858      <child
  859        link="right_wrist_yaw_link" />
  860      <axis
  861        xyz="0 0 1" />
  862      <limit
  863        lower="-0.678933079"
  864        upper="0.748746249"
  865        effort="22"
  866        velocity="18.53539666" />
  867    </joint>
  868    <link
  869      name="right_wrist_roll_link">
  870      <inertial>
  871        <origin
  872          xyz="0.004576 -0.075222 -0.003233"
  873          rpy="0 0 0" />
  874        <mass
  875          value="0.42548" />
  876        <inertia
  877          ixx="0.000900"
  878          ixy="0.000052"
  879          ixz="-0.000010"
  880          iyy="0.000303"
  881          iyz="0.000055"
  882          izz="0.001013" />
  883      </inertial>
  884      <visual>
  885        <origin
  886          xyz="0 0 0"
  887          rpy="0 0 0" />
  888        <geometry>
  889          <mesh
  890            filename="meshes/right_wrist_roll_link_with_hand.STL" />
  891        </geometry>
  892        <material
  893          name="">
  894          <color
  895            rgba="0.847 0.847 0.847 1" />
  896        </material>
  897      </visual>
  898      <collision>
  899        <origin
  900          xyz="0 0 0"
  901          rpy="0 0 0" />
  902        <geometry>
  903          <mesh
  904            filename="meshes/right_wrist_roll_link_collision.STL" />
  905        </geometry>
  906      </collision>
  907    </link>
  908    <joint
  909      name="right_wrist_roll_joint"
  910      type="revolute">
  911      <origin
  912        xyz="0 0 0"
  913        rpy="0 0 0" />
  914      <parent
  915        link="right_wrist_yaw_link" />
  916      <child
  917        link="right_wrist_roll_link" />
  918      <axis
  919        xyz="1 0 0" />
  920      <limit
  921        lower="-0.925024504"
  922        upper="1.361356817"
  923        effort="22"
  924        velocity="18.53539666" />
  925    </joint>
  926    <link
  927      name="waist_pitch_link">
  928      <inertial>
  929        <origin
  930          xyz="-0.000276 0.000000 -0.003164"
  931          rpy="0 0 0" />
  932        <mass
  933          value="0.1325" />
  934        <inertia
  935          ixx="0.000019"
  936          ixy="0.000000"
  937          ixz="0.000000"
  938          iyy="0.000018"
  939          iyz="0.000000"
  940          izz="0.000027" />
  941      </inertial>
  942      <visual>
  943        <origin
  944          xyz="0 0 0"
  945          rpy="0 0 0" />
  946        <geometry>
  947          <mesh
  948            filename="meshes/waist_pitch_link.STL" />
  949        </geometry>
  950        <material
  951          name="">
  952          <color
  953            rgba="0.2078 0.2078 0.2078 1" />
  954        </material>
  955      </visual>
  956    </link>
  957    <joint
  958      name="waist_pitch_joint"
  959      type="revolute">
  960      <origin
  961        xyz="0.0583 0 -0.0745"
  962        rpy="0 0 0" />
  963      <parent
  964        link="trunk" />
  965      <child
  966        link="waist_pitch_link" />
  967      <axis
  968        xyz="0 1 0" />
  969      <limit
  970        lower="-0.750491578"
  971        upper="0.558505361"
  972        effort="138"
  973        velocity="11.88569221" />
  974    </joint>
  975    <link
  976      name="waist_roll_link">
  977      <inertial>
  978        <origin
  979          xyz="0.000390 0.000105 -0.060020"
  980          rpy="0 0 0" />
  981        <mass
  982          value="1.62248" />
  983        <inertia
  984          ixx="0.001816"
  985          ixy="0.000000"
  986          ixz="0.000011"
  987          iyy="0.001829"
  988          iyz="0.000001"
  989          izz="0.000987" />
  990      </inertial>
  991      <visual>
  992        <origin
  993          xyz="0 0 0"
  994          rpy="0 0 0" />
  995        <geometry>
  996          <mesh
  997            filename="meshes/waist_roll_link.STL" />
  998        </geometry>
  999        <material
 1000          name="">
 1001          <color
 1002            rgba="0.2078 0.2078 0.2078 1" />
 1003        </material>
 1004      </visual>
 1005    </link>
 1006    <joint
 1007      name="waist_roll_joint"
 1008      type="revolute">
 1009      <origin
 1010        xyz="0.0027 0 -0.008"
 1011        rpy="0 0 0" />
 1012      <parent
 1013        link="waist_pitch_link" />
 1014      <child
 1015        link="waist_roll_link" />
 1016      <axis
 1017        xyz="1 0 0" />
 1018      <limit
 1019        lower="-0.357792497"
 1020        upper="0.357792497"
 1021        effort="144"
 1022        velocity="9.50855376" />
 1023    </joint>
 1024    <link
 1025      name="waist_yaw_link">
 1026      <inertial>
 1027        <origin
 1028          xyz="0.000386 0.000002 -0.079302"
 1029          rpy="0 0 0" />
 1030        <mass
 1031          value="3.44095" />
 1032        <inertia
 1033          ixx="0.009967"
 1034          ixy="-0.000005"
 1035          ixz="0.000021"
 1036          iyy="0.004833"
 1037          iyz="0.000000"
 1038          izz="0.009439" />
 1039      </inertial>
 1040      <visual>
 1041        <origin
 1042          xyz="0 0 0"
 1043          rpy="0 0 0" />
 1044        <geometry>
 1045          <mesh
 1046            filename="meshes/waist_yaw_link.STL" />
 1047        </geometry>
 1048        <material
 1049          name="">
 1050          <color
 1051            rgba="0.847 0.847 0.847 1" />
 1052        </material>
 1053      </visual>
 1054      <collision>
 1055        <origin
 1056          xyz="0 0 0"
 1057          rpy="0 0 0" />
 1058        <geometry>
 1059          <mesh
 1060            filename="meshes/waist_yaw_link_collision.STL" />
 1061        </geometry>
 1062      </collision>
 1063    </link>
 1064    <joint
 1065      name="waist_yaw_joint"
 1066      type="revolute">
 1067      <origin
 1068        xyz="0 0 -0.0832"
 1069        rpy="0 0 0" />
 1070      <parent
 1071        link="waist_roll_link" />
 1072      <child
 1073        link="waist_yaw_link" />
 1074      <axis
 1075        xyz="0 0 1" />
 1076      <limit
 1077        lower="-2.408554368"
 1078        upper="2.408554368"
 1079        effort="135"
 1080        velocity="20.94395102" />
 1081    </joint>
 1082    <link
 1083      name="left_hip_pitch_link">
 1084      <inertial>
 1085        <origin
 1086          xyz="-0.012810 0.039172 -0.056087"
 1087          rpy="0 0 0" />
 1088        <mass
 1089          value="1.4465" />
 1090        <inertia
 1091          ixx="0.001481"
 1092          ixy="-0.000023"
 1093          ixz="0.000051"
 1094          iyy="0.001345"
 1095          iyz="-0.000084"
 1096          izz="0.001207" />
 1097      </inertial>
 1098      <visual>
 1099        <origin
 1100          xyz="0 0 0"
 1101          rpy="0 0 0" />
 1102        <geometry>
 1103          <mesh
 1104            filename="meshes/left_hip_pitch_link.STL" />
 1105        </geometry>
 1106        <material
 1107          name="">
 1108          <color
 1109            rgba="0.847 0.847 0.847 1" />
 1110        </material>
 1111      </visual>
 1112      <collision>
 1113        <origin
 1114          xyz="-0.006 0.040414 -0.058925"
 1115          rpy="0 1.5707963267948966 0" />
 1116        <geometry>
 1117          <cylinder
 1118            radius="0.04"
 1119            length="0.11" />
 1120        </geometry>
 1121      </collision>
 1122    </link>
 1123    <joint
 1124      name="left_hip_pitch_joint"
 1125      type="revolute">
 1126      <origin
 1127        xyz="0 0.076211 -0.090904"
 1128        rpy="-0.2618 0 0" />
 1129      <parent
 1130        link="waist_yaw_link" />
 1131      <child
 1132        link="left_hip_pitch_link" />
 1133      <axis
 1134        xyz="0 1 0" />
 1135      <limit
 1136        lower="-2.932153143"
 1137        upper="2.234021443"
 1138        effort="135"
 1139        velocity="20.94395102" />
 1140    </joint>
 1141    <link
 1142      name="left_hip_roll_link">
 1143      <inertial>
 1144        <origin
 1145          xyz="0.021535 0.000342 -0.029932"
 1146          rpy="0 0 0" />
 1147        <mass
 1148          value="0.409" />
 1149        <inertia
 1150          ixx="0.000630"
 1151          ixy="-0.000002"
 1152          ixz="0.000115"
 1153          iyy="0.000596"
 1154          iyz="-0.000002"
 1155          izz="0.000418" />
 1156      </inertial>
 1157      <visual>
 1158        <origin
 1159          xyz="0 0 0"
 1160          rpy="0 0 0" />
 1161        <geometry>
 1162          <mesh
 1163            filename="meshes/left_hip_roll_link.STL" />
 1164        </geometry>
 1165        <material
 1166          name="">
 1167          <color
 1168            rgba="0.847 0.847 0.847 1" />
 1169        </material>
 1170      </visual>
 1171      <collision>
 1172        <origin
 1173          xyz="0.005 0.0 -0.12"
 1174          rpy="0 0 0" />
 1175        <geometry>
 1176          <cylinder
 1177            radius="0.05"
 1178            length="0.12" />
 1179        </geometry>
 1180      </collision>
 1181    </link>
 1182    <joint
 1183      name="left_hip_roll_joint"
 1184      type="revolute">
 1185      <origin
 1186        xyz="0 0.040414 -0.058925"
 1187        rpy="0.2618 0 0" />
 1188      <parent
 1189        link="left_hip_pitch_link" />
 1190      <child
 1191        link="left_hip_roll_link" />
 1192      <axis
 1193        xyz="1 0 0" />
 1194      <limit
 1195        lower="-0.575958653"
 1196        upper="1.535889742"
 1197        effort="135"
 1198        velocity="20.94395102" />
 1199    </joint>
 1200    <link
 1201      name="left_hip_yaw_link">
 1202      <inertial>
 1203        <origin
 1204          xyz="-0.012074 -0.0088744 -0.120867"
 1205          rpy="0 0 0" />
 1206        <mass
 1207          value="3.0381" />
 1208        <inertia
 1209          ixx="0.022958"
 1210          ixy="0.000442"
 1211          ixz="0.003217"
 1212          iyy="0.023323"
 1213          iyz="0.002324"
 1214          izz="0.003711" />
 1215      </inertial>
 1216      <visual>
 1217        <origin
 1218          xyz="0 0 0"
 1219          rpy="0 0 0" />
 1220        <geometry>
 1221          <mesh
 1222            filename="meshes/left_hip_yaw_link.STL" />
 1223        </geometry>
 1224        <material
 1225          name="">
 1226          <color
 1227            rgba="0.847 0.847 0.847 1" />
 1228        </material>
 1229      </visual>
 1230      <collision>
 1231        <origin
 1232          xyz="-0.025 -0.013 -0.205"
 1233          rpy="1.5707963267948966 0 0" />
 1234        <geometry>
 1235          <cylinder
 1236            radius="0.05"
 1237            length="0.11" />
 1238        </geometry>
 1239      </collision>
 1240    </link>
 1241    <joint
 1242      name="left_hip_yaw_joint"
 1243      type="revolute">
 1244      <origin
 1245        xyz="0.0052077 0 -0.069095"
 1246        rpy="0 0 0" />
 1247      <parent
 1248        link="left_hip_roll_link" />
 1249      <child
 1250        link="left_hip_yaw_link" />
 1251      <axis
 1252        xyz="0 0 1" />
 1253      <limit
 1254        lower="-2.757620218"
 1255        upper="2.757620218"
 1256        effort="135"
 1257        velocity="20.94395102" />
 1258    </joint>
 1259    <link
 1260      name="left_knee_pitch_link">
 1261      <inertial>
 1262        <origin
 1263          xyz="0.026976 0.001486 -0.136575"
 1264          rpy="0 0 0" />
 1265        <mass
 1266          value="2.7266" />
 1267        <inertia
 1268          ixx="0.016508"
 1269          ixy="-0.000114"
 1270          ixz="-0.001286"
 1271          iyy="0.016697"
 1272          iyz="0.000509"
 1273          izz="0.002297" />
 1274      </inertial>
 1275      <visual>
 1276        <origin
 1277          xyz="0 0 0"
 1278          rpy="0 0 0" />
 1279        <geometry>
 1280          <mesh
 1281            filename="meshes/left_knee_pitch_link.STL" />
 1282        </geometry>
 1283        <material
 1284          name="">
 1285          <color
 1286            rgba="0.847 0.847 0.847 1" />
 1287        </material>
 1288      </visual>
 1289      <collision>
 1290        <origin
 1291          xyz="0.026 0.0 -0.17"
 1292          rpy="0 0 0" />
 1293        <geometry>
 1294          <box
 1295            size="0.105 0.09 0.17" />
 1296        </geometry>
 1297      </collision>
 1298    </link>
 1299    <joint
 1300      name="left_knee_pitch_joint"
 1301      type="revolute">
 1302      <origin
 1303        xyz="-0.0283 0 -0.20868"
 1304        rpy="0 0 0" />
 1305      <parent
 1306        link="left_hip_yaw_link" />
 1307      <child
 1308        link="left_knee_pitch_link" />
 1309      <axis
 1310        xyz="0 1 0" />
 1311      <limit
 1312        lower="0.0"
 1313        upper="2.583087293"
 1314        effort="135"
 1315        velocity="20.94395102" />
 1316    </joint>
 1317    <link
 1318      name="left_ankle_pitch_link">
 1319      <inertial>
 1320        <origin
 1321          xyz="-0.000276 0.000000 -0.003164"
 1322          rpy="0 0 0" />
 1323        <mass
 1324          value="0.1274" />
 1325        <inertia
 1326          ixx="0.000019"
 1327          ixy="0.000000"
 1328          ixz="0.000000"
 1329          iyy="0.000018"
 1330          iyz="0.000000"
 1331          izz="0.000027" />
 1332      </inertial>
 1333      <visual>
 1334        <origin
 1335          xyz="0 0 0"
 1336          rpy="0 0 0" />
 1337        <geometry>
 1338          <mesh
 1339            filename="meshes/left_ankle_pitch_link.STL" />
 1340        </geometry>
 1341        <material
 1342          name="">
 1343          <color
 1344            rgba="0.847 0.847 0.847 1" />
 1345        </material>
 1346      </visual>
 1347    </link>
 1348    <joint
 1349      name="left_ankle_pitch_joint"
 1350      type="revolute">
 1351      <origin
 1352        xyz="0.029576 0 -0.33515"
 1353        rpy="0 0 0" />
 1354      <parent
 1355        link="left_knee_pitch_link" />
 1356      <child
 1357        link="left_ankle_pitch_link" />
 1358      <axis
 1359        xyz="0 1 0" />
 1360      <limit
 1361        lower="-0.645771823"
 1362        upper="0.331612558"
 1363        effort="132"
 1364        velocity="16.63996909" />
 1365    </joint>
 1366    <link
 1367      name="left_ankle_roll_link">
 1368      <inertial>
 1369        <origin
 1370          xyz="0.028351 -0.000058 -0.012984"
 1371          rpy="0 0 0" />
 1372        <mass
 1373          value="0.5237" />
 1374        <inertia
 1375          ixx="0.000274"
 1376          ixy="0.000002"
 1377          ixz="-0.000088"
 1378          iyy="0.001677"
 1379          iyz="0.000000"
 1380          izz="0.001766" />
 1381      </inertial>
 1382      <visual>
 1383        <origin
 1384          xyz="0 0 0"
 1385          rpy="0 0 0" />
 1386        <geometry>
 1387          <mesh
 1388            filename="meshes/left_ankle_roll_link.STL" />
 1389        </geometry>
 1390        <material
 1391          name="">
 1392          <color
 1393            rgba="0.2078 0.2078 0.2078 1" />
 1394        </material>
 1395      </visual>
 1396      <collision>
 1397        <origin
 1398          xyz="0 0 0"
 1399          rpy="0 0 0" />
 1400        <geometry>
 1401          <mesh
 1402            filename="meshes/left_ankle_roll_link.STL" />
 1403        </geometry>
 1404      </collision>
 1405    </link>
 1406    <joint
 1407      name="left_ankle_roll_joint"
 1408      type="revolute">
 1409      <origin
 1410        xyz="0 0 -0.008"
 1411        rpy="0 0 0" />
 1412      <parent
 1413        link="left_ankle_pitch_link" />
 1414      <child
 1415        link="left_ankle_roll_link" />
 1416      <axis
 1417        xyz="1 0 0" />
 1418      <limit
 1419        lower="-0.314159265"
 1420        upper="0.314159265"
 1421        effort="72"
 1422        velocity="23.77138441" />
 1423    </joint>
 1424    <link
 1425      name="right_hip_pitch_link">
 1426      <inertial>
 1427        <origin
 1428          xyz="-0.012810 -0.039172 -0.056087"
 1429          rpy="0 0 0" />
 1430        <mass
 1431          value="1.4465" />
 1432        <inertia
 1433          ixx="0.001481"
 1434          ixy="0.000023"
 1435          ixz="0.000051"
 1436          iyy="0.001345"
 1437          iyz="0.000084"
 1438          izz="0.001207" />
 1439      </inertial>
 1440      <visual>
 1441        <origin
 1442          xyz="0 0 0"
 1443          rpy="0 0 0" />
 1444        <geometry>
 1445          <mesh
 1446            filename="meshes/right_hip_pitch_link.STL" />
 1447        </geometry>
 1448        <material
 1449          name="">
 1450          <color
 1451            rgba="0.847 0.847 0.847 1" />
 1452        </material>
 1453      </visual>
 1454      <collision>
 1455        <origin
 1456          xyz="-0.006 -0.040414 -0.058925"
 1457          rpy="0 1.5707963267948966 0" />
 1458        <geometry>
 1459          <cylinder
 1460            radius="0.04"
 1461            length="0.11" />
 1462        </geometry>
 1463      </collision>
 1464    </link>
 1465    <joint
 1466      name="right_hip_pitch_joint"
 1467      type="revolute">
 1468      <origin
 1469        xyz="0 -0.076211 -0.090904"
 1470        rpy="0.2618 0 0" />
 1471      <parent
 1472        link="waist_yaw_link" />
 1473      <child
 1474        link="right_hip_pitch_link" />
 1475      <axis
 1476        xyz="0 1 0" />
 1477      <limit
 1478        lower="-2.932153143"
 1479        upper="2.234021443"
 1480        effort="135"
 1481        velocity="20.94395102" />
 1482    </joint>
 1483    <link
 1484      name="right_hip_roll_link">
 1485      <inertial>
 1486        <origin
 1487          xyz="0.021535 -0.000342 -0.029932"
 1488          rpy="0 0 0" />
 1489        <mass
 1490          value="0.409" />
 1491        <inertia
 1492          ixx="0.000630"
 1493          ixy="0.000002"
 1494          ixz="0.000115"
 1495          iyy="0.000596"
 1496          iyz="0.000002"
 1497          izz="0.000418" />
 1498      </inertial>
 1499      <visual>
 1500        <origin
 1501          xyz="0 0 0"
 1502          rpy="0 0 0" />
 1503        <geometry>
 1504          <mesh
 1505            filename="meshes/right_hip_roll_link.STL" />
 1506        </geometry>
 1507        <material
 1508          name="">
 1509          <color
 1510            rgba="0.847 0.847 0.847 1" />
 1511        </material>
 1512      </visual>
 1513      <collision>
 1514        <origin
 1515          xyz="0.005 0.0 -0.12"
 1516          rpy="0 0 0" />
 1517        <geometry>
 1518          <cylinder
 1519            radius="0.05"
 1520            length="0.12" />
 1521        </geometry>
 1522      </collision>
 1523    </link>
 1524    <joint
 1525      name="right_hip_roll_joint"
 1526      type="revolute">
 1527      <origin
 1528        xyz="0 -0.040414 -0.058925"
 1529        rpy="-0.2618 0 0" />
 1530      <parent
 1531        link="right_hip_pitch_link" />
 1532      <child
 1533        link="right_hip_roll_link" />
 1534      <axis
 1535        xyz="1 0 0" />
 1536      <limit
 1537        lower="-1.535889742"
 1538        upper="0.575958653"
 1539        effort="135"
 1540        velocity="20.94395102" />
 1541    </joint>
 1542    <link
 1543      name="right_hip_yaw_link">
 1544      <inertial>
 1545        <origin
 1546          xyz="-0.012074 0.0088744 -0.120867"
 1547          rpy="0 0 0" />
 1548        <mass
 1549          value="3.0381" />
 1550        <inertia
 1551          ixx="0.022958"
 1552          ixy="-0.000442"
 1553          ixz="0.003217"
 1554          iyy="0.023323"
 1555          iyz="-0.002324"
 1556          izz="0.003711" />
 1557      </inertial>
 1558      <visual>
 1559        <origin
 1560          xyz="0 0 0"
 1561          rpy="0 0 0" />
 1562        <geometry>
 1563          <mesh
 1564            filename="meshes/right_hip_yaw_link.STL" />
 1565        </geometry>
 1566        <material
 1567          name="">
 1568          <color
 1569            rgba="0.847 0.847 0.847 1" />
 1570        </material>
 1571      </visual>
 1572      <collision>
 1573        <origin
 1574          xyz="-0.025 0.013 -0.205"
 1575          rpy="1.5707963267948966 0 0" />
 1576        <geometry>
 1577          <cylinder
 1578            radius="0.05"
 1579            length="0.11" />
 1580        </geometry>
 1581      </collision>
 1582    </link>
 1583    <joint
 1584      name="right_hip_yaw_joint"
 1585      type="revolute">
 1586      <origin
 1587        xyz="0.0052077 0 -0.069095"
 1588        rpy="0 0 0" />
 1589      <parent
 1590        link="right_hip_roll_link" />
 1591      <child
 1592        link="right_hip_yaw_link" />
 1593      <axis
 1594        xyz="0 0 1" />
 1595      <limit
 1596        lower="-2.757620218"
 1597        upper="2.757620218"
 1598        effort="135"
 1599        velocity="20.94395102" />
 1600    </joint>
 1601    <link
 1602      name="right_knee_pitch_link">
 1603      <inertial>
 1604        <origin
 1605          xyz="0.026976 -0.001486 -0.136575"
 1606          rpy="0 0 0" />
 1607        <mass
 1608          value="2.7266" />
 1609        <inertia
 1610          ixx="0.016508"
 1611          ixy="0.000114"
 1612          ixz="-0.001286"
 1613          iyy="0.016697"
 1614          iyz="-0.000509"
 1615          izz="0.002297" />
 1616      </inertial>
 1617      <visual>
 1618        <origin
 1619          xyz="0 0 0"
 1620          rpy="0 0 0" />
 1621        <geometry>
 1622          <mesh
 1623            filename="meshes/right_knee_pitch_link.STL" />
 1624        </geometry>
 1625        <material
 1626          name="">
 1627          <color
 1628            rgba="0.847 0.847 0.847 1" />
 1629        </material>
 1630      </visual>
 1631      <collision>
 1632        <origin
 1633          xyz="0.026 0.0 -0.17"
 1634          rpy="0 0 0" />
 1635        <geometry>
 1636          <box
 1637            size="0.105 0.09 0.17" />
 1638        </geometry>
 1639      </collision>
 1640    </link>
 1641    <joint
 1642      name="right_knee_pitch_joint"
 1643      type="revolute">
 1644      <origin
 1645        xyz="-0.0283 0 -0.20868"
 1646        rpy="0 0 0" />
 1647      <parent
 1648        link="right_hip_yaw_link" />
 1649      <child
 1650        link="right_knee_pitch_link" />
 1651      <axis
 1652        xyz="0 1 0" />
 1653      <limit
 1654        lower="0.0"
 1655        upper="2.583087293"
 1656        effort="135"
 1657        velocity="20.94395102" />
 1658    </joint>
 1659    <link
 1660      name="right_ankle_pitch_link">
 1661      <inertial>
 1662        <origin
 1663          xyz="-0.000276 0.000000 -0.003164"
 1664          rpy="0 0 0" />
 1665        <mass
 1666          value="0.1274" />
 1667        <inertia
 1668          ixx="0.000019"
 1669          ixy="0.000000"
 1670          ixz="0.000000"
 1671          iyy="0.000018"
 1672          iyz="0.000000"
 1673          izz="0.000027" />
 1674      </inertial>
 1675      <visual>
 1676        <origin
 1677          xyz="0 0 0"
 1678          rpy="0 0 0" />
 1679        <geometry>
 1680          <mesh
 1681            filename="meshes/right_ankle_pitch_link.STL" />
 1682        </geometry>
 1683        <material
 1684          name="">
 1685          <color
 1686            rgba="0.847 0.847 0.847 1" />
 1687        </material>
 1688      </visual>
 1689    </link>
 1690    <joint
 1691      name="right_ankle_pitch_joint"
 1692      type="revolute">
 1693      <origin
 1694        xyz="0.029576 0 -0.33515"
 1695        rpy="0 0 0" />
 1696      <parent
 1697        link="right_knee_pitch_link" />
 1698      <child
 1699        link="right_ankle_pitch_link" />
 1700      <axis
 1701        xyz="0 1 0" />
 1702      <limit
 1703        lower="-0.645771823"
 1704        upper="0.331612558"
 1705        effort="132"
 1706        velocity="16.63996909" />
 1707    </joint>
 1708    <link
 1709      name="right_ankle_roll_link">
 1710      <inertial>
 1711        <origin
 1712          xyz="0.028351 0.000058 -0.012984"
 1713          rpy="0 0 0" />
 1714        <mass
 1715          value="0.5237" />
 1716        <inertia
 1717          ixx="0.000274"
 1718          ixy="0.000002"
 1719          ixz="-0.000088"
 1720          iyy="0.001677"
 1721          iyz="0.000000"
 1722          izz="0.001766" />
 1723      </inertial>
 1724      <visual>
 1725        <origin
 1726          xyz="0 0 0"
 1727          rpy="0 0 0" />
 1728        <geometry>
 1729          <mesh
 1730            filename="meshes/right_ankle_roll_link.STL" />
 1731        </geometry>
 1732        <material
 1733          name="">
 1734          <color
 1735            rgba="0.2078 0.2078 0.2078 1" />
 1736        </material>
 1737      </visual>
 1738      <collision>
 1739        <origin
 1740          xyz="0 0 0"
 1741          rpy="0 0 0" />
 1742        <geometry>
 1743          <mesh
 1744            filename="meshes/right_ankle_roll_link.STL" />
 1745        </geometry>
 1746      </collision>
 1747    </link>
 1748    <joint
 1749      name="right_ankle_roll_joint"
 1750      type="revolute">
 1751      <origin
 1752        xyz="0 0 -0.008"
 1753        rpy="0 0 0" />
 1754      <parent
 1755        link="right_ankle_pitch_link" />
 1756      <child
 1757        link="right_ankle_roll_link" />
 1758      <axis
 1759        xyz="1 0 0" />
 1760      <limit
 1761        lower="-0.314159265"
 1762        upper="0.314159265"
 1763        effort="72"
 1764        velocity="23.77138441" />
 1765    </joint>
 1766    <link
 1767      name="logo">
 1768      <inertial>
 1769        <origin
 1770          xyz="0 0 0"
 1771          rpy="0 0 0" />
 1772        <mass
 1773          value="0.001" />
 1774        <inertia
 1775          ixx="0.000001"
 1776          ixy="0.00000"
 1777          ixz="0.00000"
 1778          iyy="0.000001"
 1779          iyz="0.00000"
 1780          izz="0.000001" />
 1781      </inertial>
 1782      <visual>
 1783        <origin
 1784          xyz="0 0 0"
 1785          rpy="0 0 0" />
 1786        <geometry>
 1787          <mesh
 1788            filename="meshes/logo.STL" />
 1789        </geometry>
 1790        <material
 1791          name="">
 1792          <color
 1793            rgba="0.2078 0.2078 0.2078 1" />
 1794        </material>
 1795      </visual>
 1796    </link>
 1797    <joint
 1798      name="logo"
 1799      type="fixed">
 1800      <origin
 1801        xyz="0 0 0"
 1802        rpy="0 0 0" />
 1803      <parent
 1804        link="trunk" />
 1805      <child
 1806        link="logo" />
 1807      <axis
 1808        xyz="0 0 0" />
 1809    </joint>
 1810  
 1811    <link name="head_booster_stereo_rgb_link" />
 1812    <joint name="head_booster_stereo_rgb_joint" type="fixed">
 1813      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" />
 1814      <parent link="head_pitch_link" />
 1815      <child link="head_booster_stereo_rgb_link" />
 1816    </joint>
 1817  
 1818    <link name="waist_booster_stereo_rgb_link" />
 1819    <joint name="waist_booster_stereo_rgb_joint" type="fixed">
 1820      <origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" />
 1821      <parent link="trunk" />
 1822      <child link="waist_booster_stereo_rgb_link" />
 1823    </joint>
 1824  
 1825  </robot>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0" encoding="utf-8"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0" encoding="utf-8"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;robot | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 3 | name="T2_31dof"&gt; | Configuration field | Sets name to "T2_31dof"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | &lt;!-- &lt;mujoco&gt; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | &lt;compiler meshdir="meshes/" balanceinertia="true" discardvisual="false"/&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 7 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 8 | &lt;link name="world"/&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 9 | &lt;joint name="world_joint" type="floating"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 10 | &lt;origin xyz="0 0 0"/&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 11 | &lt;parent link="world"/&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 12 | &lt;child link="trunk"/&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 13 | &lt;/joint&gt; --&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 16 | name="trunk"&gt; | Configuration field | Sets name to "trunk"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 18 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 19 | xyz="0.050015 -0.000463 0.074569" | Configuration field | Sets xyz to "0.050015 -0.000463 0.074569". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 22 | value="9.7137" /&gt; | Configuration field | Sets value to "9.7137" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 24 | ixx="0.091673" | Configuration field | Sets ixx to "0.091673". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | ixy="-0.000209" | Configuration field | Sets ixy to "-0.000209". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | ixz="0.000530" | Configuration field | Sets ixz to "0.000530". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | iyy="0.066071" | Configuration field | Sets iyy to "0.066071". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | iyz="0.000236" | Configuration field | Sets iyz to "0.000236". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | izz="0.044502" /&gt; | Configuration field | Sets izz to "0.044502" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 31 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 32 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 33 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 36 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | filename="meshes/trunk.STL" /&gt; | Configuration field | Sets filename to "meshes/trunk.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 39 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 40 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 42 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 44 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 45 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 46 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 47 | xyz="0.06 0 0.09" | Configuration field | Sets xyz to "0.06 0 0.09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 50 | &lt;box | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 51 | size="0.16 0.2 0.25" /&gt; | Configuration field | Sets size to "0.16 0.2 0.25" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 53 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 54 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 55 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 56 | name="head_yaw_link"&gt; | Configuration field | Sets name to "head_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 58 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 59 | xyz="-0.000027 -0.002413 0.075111" | Configuration field | Sets xyz to "-0.000027 -0.002413 0.075111". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 62 | value="0.57676" /&gt; | Configuration field | Sets value to "0.57676" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 64 | ixx="0.000682" | Configuration field | Sets ixx to "0.000682". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | ixy="-0.000001" | Configuration field | Sets ixy to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | iyy="0.000663" | Configuration field | Sets iyy to "0.000663". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | iyz="-0.0000116" | Configuration field | Sets iyz to "-0.0000116". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | izz="0.000330" /&gt; | Configuration field | Sets izz to "0.000330" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 71 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 72 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 73 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 76 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 77 | filename="meshes/head_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/head_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 79 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 80 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 82 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 84 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 85 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 86 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 87 | name="aa_head_yaw_joint" | Configuration field | Sets name to "aa_head_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 90 | xyz="0.0537 0 0.2174" | Configuration field | Sets xyz to "0.0537 0 0.2174". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 93 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 95 | link="head_yaw_link" /&gt; | Configuration field | Sets link to "head_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 97 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 99 | lower="-1.099557429" | Configuration field | Sets lower to "-1.099557429". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | upper="1.099557429" | Configuration field | Sets upper to "1.099557429". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 104 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 105 | name="head_pitch_link"&gt; | Configuration field | Sets name to "head_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 107 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 108 | xyz="0.030031 0.000746 0.054589" | Configuration field | Sets xyz to "0.030031 0.000746 0.054589". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 111 | value="0.98608" /&gt; | Configuration field | Sets value to "0.98608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 113 | ixx="0.004503" | Configuration field | Sets ixx to "0.004503". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | ixy="0.000070" | Configuration field | Sets ixy to "0.000070". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | ixz="0.000093" | Configuration field | Sets ixz to "0.000093". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | iyy="0.005049" | Configuration field | Sets iyy to "0.005049". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | iyz="0.000081" | Configuration field | Sets iyz to "0.000081". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | izz="0.004552" /&gt; | Configuration field | Sets izz to "0.004552" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 120 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 121 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 122 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 125 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 126 | filename="meshes/head_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/head_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 128 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 129 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 131 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 133 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 134 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 135 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 136 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 139 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 140 | filename="meshes/head_pitch_link_collision.STL" /&gt; | Configuration field | Sets filename to "meshes/head_pitch_link_collision.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 142 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 143 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 144 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 145 | name="head_pitch_joint" | Configuration field | Sets name to "head_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 148 | xyz="0 0 0.08506" | Configuration field | Sets xyz to "0 0 0.08506". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 151 | link="head_yaw_link" /&gt; | Configuration field | Sets link to "head_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 153 | link="head_pitch_link" /&gt; | Configuration field | Sets link to "head_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 155 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 157 | lower="-0.314159265" | Configuration field | Sets lower to "-0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | upper="0.401425728" | Configuration field | Sets upper to "0.401425728". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 162 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 163 | name="left_shoulder_pitch_link"&gt; | Configuration field | Sets name to "left_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 165 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 166 | xyz="0.011491 0.046750 -0.010016" | Configuration field | Sets xyz to "0.011491 0.046750 -0.010016". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 169 | value="0.827" /&gt; | Configuration field | Sets value to "0.827" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 171 | ixx="0.000548" | Configuration field | Sets ixx to "0.000548". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | ixy="0.000021" | Configuration field | Sets ixy to "0.000021". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | ixz="-0.000003" | Configuration field | Sets ixz to "-0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | iyy="0.000500" | Configuration field | Sets iyy to "0.000500". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | iyz="-0.000024" | Configuration field | Sets iyz to "-0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | izz="0.000548" /&gt; | Configuration field | Sets izz to "0.000548" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 178 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 179 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 180 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 183 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 184 | filename="meshes/left_shoulder_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_shoulder_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 186 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 187 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 189 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 191 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 192 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 193 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 194 | name="left_shoulder_pitch_joint" | Configuration field | Sets name to "left_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 197 | xyz="0.0615 0.11422 0.16458" | Configuration field | Sets xyz to "0.0615 0.11422 0.16458". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | rpy="0.13963 0 0" /&gt; | Configuration field | Sets rpy to "0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 200 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 202 | link="left_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "left_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 204 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 206 | lower="-3.019419606" | Configuration field | Sets lower to "-3.019419606". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | upper="1.710422667" | Configuration field | Sets upper to "1.710422667". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | effort="74" | Configuration field | Sets effort to "74". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | velocity="23.45722515" /&gt; | Configuration field | Sets velocity to "23.45722515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 211 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 212 | name="left_shoulder_roll_link"&gt; | Configuration field | Sets name to "left_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 214 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 215 | xyz="0.010335 0.072674 0.000074" | Configuration field | Sets xyz to "0.010335 0.072674 0.000074". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 218 | value="0.8301" /&gt; | Configuration field | Sets value to "0.8301" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 220 | ixx="0.001117" | Configuration field | Sets ixx to "0.001117". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | ixy="-0.000151" | Configuration field | Sets ixy to "-0.000151". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | ixz="-0.000002" | Configuration field | Sets ixz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | iyy="0.000678" | Configuration field | Sets iyy to "0.000678". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | iyz="-0.000001" | Configuration field | Sets iyz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | izz="0.001213" /&gt; | Configuration field | Sets izz to "0.001213" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 227 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 228 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 229 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 232 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 233 | filename="meshes/left_shoulder_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_shoulder_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 235 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 236 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 238 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 240 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 241 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 242 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 243 | name="left_shoulder_roll_joint" | Configuration field | Sets name to "left_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 246 | xyz="0 0.04926 -0.0107" | Configuration field | Sets xyz to "0 0.04926 -0.0107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | rpy="-0.13963 0 0" /&gt; | Configuration field | Sets rpy to "-0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 249 | link="left_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "left_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 251 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 253 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 255 | lower="-1.518436449" | Configuration field | Sets lower to "-1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | upper="1.518436449" | Configuration field | Sets upper to "1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 260 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 261 | name="left_elbow_pitch_link"&gt; | Configuration field | Sets name to "left_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 263 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 264 | xyz="0.006651 0.089887 0.003695" | Configuration field | Sets xyz to "0.006651 0.089887 0.003695". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 267 | value="0.95" /&gt; | Configuration field | Sets value to "0.95" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 269 | ixx="0.001777" | Configuration field | Sets ixx to "0.001777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | ixy="-0.000017" | Configuration field | Sets ixy to "-0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | ixz="-0.000010" | Configuration field | Sets ixz to "-0.000010". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | iyy="0.000580" | Configuration field | Sets iyy to "0.000580". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | iyz="0.000064" | Configuration field | Sets iyz to "0.000064". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | izz="0.001738" /&gt; | Configuration field | Sets izz to "0.001738" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 276 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 277 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 278 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 281 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 282 | filename="meshes/left_elbow_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_elbow_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 284 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 285 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 287 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 289 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 290 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 291 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 292 | xyz="0 -0.04 0" | Configuration field | Sets xyz to "0 -0.04 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 295 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 296 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | length="0.15" /&gt; | Configuration field | Sets length to "0.15" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 299 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 300 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 301 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 302 | name="left_elbow_pitch_joint" | Configuration field | Sets name to "left_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 305 | xyz="0.00662 0.1084 0" | Configuration field | Sets xyz to "0.00662 0.1084 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 308 | link="left_shoulder_roll_link" /&gt; | Configuration field | Sets link to "left_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 310 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 312 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 314 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 319 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 320 | name="left_elbow_yaw_link"&gt; | Configuration field | Sets name to "left_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 322 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 323 | xyz="-0.001380 0.061499 0.004207" | Configuration field | Sets xyz to "-0.001380 0.061499 0.004207". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 326 | value="0.51398" /&gt; | Configuration field | Sets value to "0.51398" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 328 | ixx="0.000702" | Configuration field | Sets ixx to "0.000702". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | ixy="0.000004" | Configuration field | Sets ixy to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | ixz="0.000001" | Configuration field | Sets ixz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | iyy="0.000364" | Configuration field | Sets iyy to "0.000364". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | iyz="-0.000110" | Configuration field | Sets iyz to "-0.000110". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | izz="0.000646" /&gt; | Configuration field | Sets izz to "0.000646" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 335 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 336 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 337 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 340 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 341 | filename="meshes/left_elbow_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_elbow_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 343 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 344 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 346 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 348 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 349 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 350 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 351 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 354 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 355 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | length="0.08" /&gt; | Configuration field | Sets length to "0.08" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 358 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 359 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 360 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 361 | name="left_elbow_yaw_joint" | Configuration field | Sets name to "left_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 364 | xyz="0.0059 0.109 0" | Configuration field | Sets xyz to "0.0059 0.109 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 367 | link="left_elbow_pitch_link" /&gt; | Configuration field | Sets link to "left_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 369 | link="left_elbow_yaw_link" /&gt; | Configuration field | Sets link to "left_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 371 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 373 | lower="-2.103121749" | Configuration field | Sets lower to "-2.103121749". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | upper="0.0" | Configuration field | Sets upper to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 378 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 379 | name="left_wrist_pitch_link"&gt; | Configuration field | Sets name to "left_wrist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 381 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 382 | xyz="-0.000019 0.047083 0.001560" | Configuration field | Sets xyz to "-0.000019 0.047083 0.001560". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 385 | value="0.58371" /&gt; | Configuration field | Sets value to "0.58371" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 387 | ixx="0.000669" | Configuration field | Sets ixx to "0.000669". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | iyy="0.000433" | Configuration field | Sets iyy to "0.000433". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | iyz="-0.000007" | Configuration field | Sets iyz to "-0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | izz="0.000593" /&gt; | Configuration field | Sets izz to "0.000593" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 394 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 395 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 396 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 399 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 400 | filename="meshes/left_wrist_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_wrist_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 402 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 403 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 405 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 407 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 408 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 409 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 410 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 413 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 414 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | length="0.10" /&gt; | Configuration field | Sets length to "0.10" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 417 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 418 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 419 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 420 | name="left_wrist_pitch_joint" | Configuration field | Sets name to "left_wrist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 423 | xyz="-0.00092228 0.094 0" | Configuration field | Sets xyz to "-0.00092228 0.094 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 426 | link="left_elbow_yaw_link" /&gt; | Configuration field | Sets link to "left_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 428 | link="left_wrist_pitch_link" /&gt; | Configuration field | Sets link to "left_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 430 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 432 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 437 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 438 | name="left_wrist_yaw_link"&gt; | Configuration field | Sets name to "left_wrist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 440 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 441 | xyz="0.004067 -0.001319 0.000413" | Configuration field | Sets xyz to "0.004067 -0.001319 0.000413". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 444 | value="0.35861" /&gt; | Configuration field | Sets value to "0.35861" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 446 | ixx="0.000232" | Configuration field | Sets ixx to "0.000232". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | ixy="0.000001" | Configuration field | Sets ixy to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | iyy="0.000237" | Configuration field | Sets iyy to "0.000237". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | iyz="-0.000004" | Configuration field | Sets iyz to "-0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | izz="0.000237" /&gt; | Configuration field | Sets izz to "0.000237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 453 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 454 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 455 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 458 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 459 | filename="meshes/left_wrist_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_wrist_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 461 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 462 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 464 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 466 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 467 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 468 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 469 | name="left_wrist_yaw_joint" | Configuration field | Sets name to "left_wrist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 472 | xyz="0 0.118 0" | Configuration field | Sets xyz to "0 0.118 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 475 | link="left_wrist_pitch_link" /&gt; | Configuration field | Sets link to "left_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 477 | link="left_wrist_yaw_link" /&gt; | Configuration field | Sets link to "left_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 479 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 481 | lower="-0.748746249" | Configuration field | Sets lower to "-0.748746249". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | upper="0.678933079" | Configuration field | Sets upper to "0.678933079". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 486 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 487 | name="left_wrist_roll_link"&gt; | Configuration field | Sets name to "left_wrist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 489 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 490 | xyz="0.004576 0.075222 -0.003233" | Configuration field | Sets xyz to "0.004576 0.075222 -0.003233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 493 | value="0.42548" /&gt; | Configuration field | Sets value to "0.42548" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 495 | ixx="0.000900" | Configuration field | Sets ixx to "0.000900". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | ixy="-0.000052" | Configuration field | Sets ixy to "-0.000052". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | ixz="-0.000010" | Configuration field | Sets ixz to "-0.000010". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | iyy="0.000303" | Configuration field | Sets iyy to "0.000303". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | iyz="-0.000055" | Configuration field | Sets iyz to "-0.000055". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | izz="0.001013" /&gt; | Configuration field | Sets izz to "0.001013" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 502 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 503 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 504 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 507 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 508 | filename="meshes/left_wrist_roll_link_with_hand.STL" /&gt; | Configuration field | Sets filename to "meshes/left_wrist_roll_link_with_hand.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 510 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 511 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 513 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 515 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 516 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 517 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 518 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 521 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 522 | filename="meshes/left_wrist_roll_link_collision.STL" /&gt; | Configuration field | Sets filename to "meshes/left_wrist_roll_link_collision.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 524 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 525 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 526 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 527 | name="left_wrist_roll_joint" | Configuration field | Sets name to "left_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 530 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 533 | link="left_wrist_yaw_link" /&gt; | Configuration field | Sets link to "left_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 535 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 537 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 539 | lower="-1.361356817" | Configuration field | Sets lower to "-1.361356817". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | upper="0.925024504" | Configuration field | Sets upper to "0.925024504". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 544 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 545 | name="right_shoulder_pitch_link"&gt; | Configuration field | Sets name to "right_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 547 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 548 | xyz="0.011491 -0.046750 -0.010016" | Configuration field | Sets xyz to "0.011491 -0.046750 -0.010016". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 551 | value="0.827" /&gt; | Configuration field | Sets value to "0.827" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 553 | ixx="0.000548" | Configuration field | Sets ixx to "0.000548". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | ixy="-0.000021" | Configuration field | Sets ixy to "-0.000021". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | ixz="-0.000003" | Configuration field | Sets ixz to "-0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | iyy="0.000500" | Configuration field | Sets iyy to "0.000500". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | iyz="0.000024" | Configuration field | Sets iyz to "0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | izz="0.000548" /&gt; | Configuration field | Sets izz to "0.000548" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 560 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 561 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 562 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 565 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 566 | filename="meshes/right_shoulder_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_shoulder_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 568 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 569 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 571 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 573 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 574 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 575 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 576 | name="right_shoulder_pitch_joint" | Configuration field | Sets name to "right_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 579 | xyz="0.0615 -0.11422 0.16458" | Configuration field | Sets xyz to "0.0615 -0.11422 0.16458". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | rpy="-0.13963 0 0" /&gt; | Configuration field | Sets rpy to "-0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 582 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 584 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 586 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 588 | lower="-3.019419606" | Configuration field | Sets lower to "-3.019419606". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | upper="1.710422667" | Configuration field | Sets upper to "1.710422667". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | effort="74" | Configuration field | Sets effort to "74". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | velocity="23.45722515" /&gt; | Configuration field | Sets velocity to "23.45722515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 593 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 594 | name="right_shoulder_roll_link"&gt; | Configuration field | Sets name to "right_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 596 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 597 | xyz="0.010335 -0.072674 0.000074" | Configuration field | Sets xyz to "0.010335 -0.072674 0.000074". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 600 | value="0.8301" /&gt; | Configuration field | Sets value to "0.8301" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 602 | ixx="0.001117" | Configuration field | Sets ixx to "0.001117". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | ixy="0.000151" | Configuration field | Sets ixy to "0.000151". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | ixz="-0.000002" | Configuration field | Sets ixz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | iyy="0.000678" | Configuration field | Sets iyy to "0.000678". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | izz="0.001213" /&gt; | Configuration field | Sets izz to "0.001213" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 609 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 610 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 611 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 614 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 615 | filename="meshes/right_shoulder_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_shoulder_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 617 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 618 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 620 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 622 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 623 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 624 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 625 | name="right_shoulder_roll_joint" | Configuration field | Sets name to "right_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 628 | xyz="0 -0.04926 -0.0107" | Configuration field | Sets xyz to "0 -0.04926 -0.0107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | rpy="0.13963 0 0" /&gt; | Configuration field | Sets rpy to "0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 631 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 633 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 635 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 637 | lower="-1.518436449" | Configuration field | Sets lower to "-1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | upper="1.518436449" | Configuration field | Sets upper to "1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 642 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 643 | name="right_elbow_pitch_link"&gt; | Configuration field | Sets name to "right_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 645 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 646 | xyz="0.006651 -0.089887 0.003695" | Configuration field | Sets xyz to "0.006651 -0.089887 0.003695". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 649 | value="0.95" /&gt; | Configuration field | Sets value to "0.95" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 651 | ixx="0.001777" | Configuration field | Sets ixx to "0.001777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | ixy="0.000017" | Configuration field | Sets ixy to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | ixz="-0.000010" | Configuration field | Sets ixz to "-0.000010". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | iyy="0.000580" | Configuration field | Sets iyy to "0.000580". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | iyz="-0.000064" | Configuration field | Sets iyz to "-0.000064". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | izz="0.001738" /&gt; | Configuration field | Sets izz to "0.001738" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 658 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 659 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 660 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 663 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 664 | filename="meshes/right_elbow_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_elbow_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 666 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 667 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 669 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 671 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 672 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 673 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 674 | xyz="0 0.04 0" | Configuration field | Sets xyz to "0 0.04 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 677 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 678 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | length="0.15" /&gt; | Configuration field | Sets length to "0.15" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 681 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 682 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 683 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 684 | name="right_elbow_pitch_joint" | Configuration field | Sets name to "right_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 687 | xyz="0.00662 -0.1084 0" | Configuration field | Sets xyz to "0.00662 -0.1084 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 690 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 692 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 694 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 696 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 699 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 701 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 702 | name="right_elbow_yaw_link"&gt; | Configuration field | Sets name to "right_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 704 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 705 | xyz="-0.001380 -0.061499 0.004207" | Configuration field | Sets xyz to "-0.001380 -0.061499 0.004207". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 708 | value="0.51398" /&gt; | Configuration field | Sets value to "0.51398" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 710 | ixx="0.000702" | Configuration field | Sets ixx to "0.000702". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | ixy="-0.000004" | Configuration field | Sets ixy to "-0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | ixz="0.000001" | Configuration field | Sets ixz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | iyy="0.000364" | Configuration field | Sets iyy to "0.000364". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | iyz="0.000110" | Configuration field | Sets iyz to "0.000110". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | izz="0.000646" /&gt; | Configuration field | Sets izz to "0.000646" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 717 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 718 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 719 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 722 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 723 | filename="meshes/right_elbow_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_elbow_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 725 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 726 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 728 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 730 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 731 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 732 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 733 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 734 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 736 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 737 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | length="0.08" /&gt; | Configuration field | Sets length to "0.08" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 739 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 740 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 741 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 742 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 743 | name="right_elbow_yaw_joint" | Configuration field | Sets name to "right_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 746 | xyz="0.0059 -0.109 0" | Configuration field | Sets xyz to "0.0059 -0.109 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 747 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 748 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 749 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 751 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 752 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 753 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 755 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | upper="2.103121749" | Configuration field | Sets upper to "2.103121749". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 760 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 761 | name="right_wrist_pitch_link"&gt; | Configuration field | Sets name to "right_wrist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 763 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 764 | xyz="-0.000019 -0.047083 0.001560" | Configuration field | Sets xyz to "-0.000019 -0.047083 0.001560". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 767 | value="0.58371" /&gt; | Configuration field | Sets value to "0.58371" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 769 | ixx="0.000669" | Configuration field | Sets ixx to "0.000669". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | ixy="-0.000000" | Configuration field | Sets ixy to "-0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | iyy="0.000433" | Configuration field | Sets iyy to "0.000433". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | iyz="0.000007" | Configuration field | Sets iyz to "0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | izz="0.000593" /&gt; | Configuration field | Sets izz to "0.000593" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 776 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 777 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 778 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 781 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 782 | filename="meshes/right_wrist_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 784 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 785 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 787 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 789 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 790 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 791 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 792 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 795 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 796 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 797 | length="0.10" /&gt; | Configuration field | Sets length to "0.10" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 799 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 800 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 801 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 802 | name="right_wrist_pitch_joint" | Configuration field | Sets name to "right_wrist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 805 | xyz="-0.00092228 -0.094 0" | Configuration field | Sets xyz to "-0.00092228 -0.094 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 808 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 810 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 812 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 814 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 819 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 820 | name="right_wrist_yaw_link"&gt; | Configuration field | Sets name to "right_wrist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 822 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 823 | xyz="0.004067 0.001319 0.000413" | Configuration field | Sets xyz to "0.004067 0.001319 0.000413". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 826 | value="0.35861" /&gt; | Configuration field | Sets value to "0.35861" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 828 | ixx="0.000232" | Configuration field | Sets ixx to "0.000232". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | ixy="-0.000001" | Configuration field | Sets ixy to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | iyy="0.000237" | Configuration field | Sets iyy to "0.000237". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | iyz="0.000004" | Configuration field | Sets iyz to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | izz="0.000237" /&gt; | Configuration field | Sets izz to "0.000237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 835 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 836 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 837 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 840 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 841 | filename="meshes/right_wrist_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 843 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 844 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 846 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 848 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 849 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 850 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 851 | name="right_wrist_yaw_joint" | Configuration field | Sets name to "right_wrist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 853 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 854 | xyz="0 -0.118 0" | Configuration field | Sets xyz to "0 -0.118 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 856 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 857 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 859 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 861 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 863 | lower="-0.678933079" | Configuration field | Sets lower to "-0.678933079". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | upper="0.748746249" | Configuration field | Sets upper to "0.748746249". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 868 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 869 | name="right_wrist_roll_link"&gt; | Configuration field | Sets name to "right_wrist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 871 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 872 | xyz="0.004576 -0.075222 -0.003233" | Configuration field | Sets xyz to "0.004576 -0.075222 -0.003233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 875 | value="0.42548" /&gt; | Configuration field | Sets value to "0.42548" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 877 | ixx="0.000900" | Configuration field | Sets ixx to "0.000900". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | ixy="0.000052" | Configuration field | Sets ixy to "0.000052". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | ixz="-0.000010" | Configuration field | Sets ixz to "-0.000010". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | iyy="0.000303" | Configuration field | Sets iyy to "0.000303". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | iyz="0.000055" | Configuration field | Sets iyz to "0.000055". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 882 | izz="0.001013" /&gt; | Configuration field | Sets izz to "0.001013" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 884 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 885 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 886 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 889 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 890 | filename="meshes/right_wrist_roll_link_with_hand.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_roll_link_with_hand.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 892 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 893 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 895 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 896 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 897 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 898 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 899 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 900 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 901 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 903 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 904 | filename="meshes/right_wrist_roll_link_collision.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_roll_link_collision.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 906 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 907 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 908 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 909 | name="right_wrist_roll_joint" | Configuration field | Sets name to "right_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 911 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 912 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 913 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 915 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 916 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 917 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 919 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 921 | lower="-0.925024504" | Configuration field | Sets lower to "-0.925024504". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | upper="1.361356817" | Configuration field | Sets upper to "1.361356817". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 924 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 926 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 927 | name="waist_pitch_link"&gt; | Configuration field | Sets name to "waist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 928 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 929 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 930 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 933 | value="0.1325" /&gt; | Configuration field | Sets value to "0.1325" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 935 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 937 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 939 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 940 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 942 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 943 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 944 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 945 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 947 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 948 | filename="meshes/waist_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 950 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 951 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 952 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 953 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 955 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 956 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 957 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 958 | name="waist_pitch_joint" | Configuration field | Sets name to "waist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 959 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 960 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 961 | xyz="0.0583 0 -0.0745" | Configuration field | Sets xyz to "0.0583 0 -0.0745". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 963 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 964 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 965 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 966 | link="waist_pitch_link" /&gt; | Configuration field | Sets link to "waist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 968 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 970 | lower="-0.750491578" | Configuration field | Sets lower to "-0.750491578". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | upper="0.558505361" | Configuration field | Sets upper to "0.558505361". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 972 | effort="138" | Configuration field | Sets effort to "138". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | velocity="11.88569221" /&gt; | Configuration field | Sets velocity to "11.88569221" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 974 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 975 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 976 | name="waist_roll_link"&gt; | Configuration field | Sets name to "waist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 977 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 978 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 979 | xyz="0.000390 0.000105 -0.060020" | Configuration field | Sets xyz to "0.000390 0.000105 -0.060020". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 981 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 982 | value="1.62248" /&gt; | Configuration field | Sets value to "1.62248" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 983 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 984 | ixx="0.001816" | Configuration field | Sets ixx to "0.001816". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 985 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 986 | ixz="0.000011" | Configuration field | Sets ixz to "0.000011". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 987 | iyy="0.001829" | Configuration field | Sets iyy to "0.001829". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 988 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 989 | izz="0.000987" /&gt; | Configuration field | Sets izz to "0.000987" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 991 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 992 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 993 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 994 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 995 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 996 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 997 | filename="meshes/waist_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 998 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 999 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1000 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1002 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1004 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1005 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1006 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1007 | name="waist_roll_joint" | Configuration field | Sets name to "waist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1009 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1010 | xyz="0.0027 0 -0.008" | Configuration field | Sets xyz to "0.0027 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1011 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1012 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1013 | link="waist_pitch_link" /&gt; | Configuration field | Sets link to "waist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1015 | link="waist_roll_link" /&gt; | Configuration field | Sets link to "waist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1016 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1017 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1018 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1019 | lower="-0.357792497" | Configuration field | Sets lower to "-0.357792497". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1020 | upper="0.357792497" | Configuration field | Sets upper to "0.357792497". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1021 | effort="144" | Configuration field | Sets effort to "144". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | velocity="9.50855376" /&gt; | Configuration field | Sets velocity to "9.50855376" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1023 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1024 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1025 | name="waist_yaw_link"&gt; | Configuration field | Sets name to "waist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1027 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1028 | xyz="0.000386 0.000002 -0.079302" | Configuration field | Sets xyz to "0.000386 0.000002 -0.079302". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1029 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1030 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1031 | value="3.44095" /&gt; | Configuration field | Sets value to "3.44095" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1032 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1033 | ixx="0.009967" | Configuration field | Sets ixx to "0.009967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1034 | ixy="-0.000005" | Configuration field | Sets ixy to "-0.000005". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | ixz="0.000021" | Configuration field | Sets ixz to "0.000021". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1036 | iyy="0.004833" | Configuration field | Sets iyy to "0.004833". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1037 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1038 | izz="0.009439" /&gt; | Configuration field | Sets izz to "0.009439" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1040 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1041 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1042 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1043 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1045 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1046 | filename="meshes/waist_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1047 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1048 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1049 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1050 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1051 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1052 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1053 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1054 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1055 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1056 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1057 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1059 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1060 | filename="meshes/waist_yaw_link_collision.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_yaw_link_collision.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1061 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1062 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1063 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1064 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1065 | name="waist_yaw_joint" | Configuration field | Sets name to "waist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1066 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1067 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1068 | xyz="0 0 -0.0832" | Configuration field | Sets xyz to "0 0 -0.0832". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1069 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1070 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1071 | link="waist_roll_link" /&gt; | Configuration field | Sets link to "waist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1073 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1074 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1075 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1076 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1077 | lower="-2.408554368" | Configuration field | Sets lower to "-2.408554368". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | upper="2.408554368" | Configuration field | Sets upper to "2.408554368". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1079 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1080 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1081 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1082 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1083 | name="left_hip_pitch_link"&gt; | Configuration field | Sets name to "left_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1084 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1085 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1086 | xyz="-0.012810 0.039172 -0.056087" | Configuration field | Sets xyz to "-0.012810 0.039172 -0.056087". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1087 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1089 | value="1.4465" /&gt; | Configuration field | Sets value to "1.4465" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1090 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1091 | ixx="0.001481" | Configuration field | Sets ixx to "0.001481". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1092 | ixy="-0.000023" | Configuration field | Sets ixy to "-0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1093 | ixz="0.000051" | Configuration field | Sets ixz to "0.000051". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1094 | iyy="0.001345" | Configuration field | Sets iyy to "0.001345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | iyz="-0.000084" | Configuration field | Sets iyz to "-0.000084". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1096 | izz="0.001207" /&gt; | Configuration field | Sets izz to "0.001207" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1098 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1099 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1100 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1102 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1103 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1104 | filename="meshes/left_hip_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1105 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1106 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1107 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1108 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1109 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1110 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1111 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1112 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1113 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1114 | xyz="-0.006 0.040414 -0.058925" | Configuration field | Sets xyz to "-0.006 0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | rpy="0 1.5707963267948966 0" /&gt; | Configuration field | Sets rpy to "0 1.5707963267948966 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1116 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1117 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1118 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1119 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1121 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1122 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1123 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1124 | name="left_hip_pitch_joint" | Configuration field | Sets name to "left_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1125 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1126 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1127 | xyz="0 0.076211 -0.090904" | Configuration field | Sets xyz to "0 0.076211 -0.090904". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1128 | rpy="-0.2618 0 0" /&gt; | Configuration field | Sets rpy to "-0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1129 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1130 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1131 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1132 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1133 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1134 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1136 | lower="-2.932153143" | Configuration field | Sets lower to "-2.932153143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1137 | upper="2.234021443" | Configuration field | Sets upper to "2.234021443". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1138 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1139 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1140 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1141 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1142 | name="left_hip_roll_link"&gt; | Configuration field | Sets name to "left_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1144 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1145 | xyz="0.021535 0.000342 -0.029932" | Configuration field | Sets xyz to "0.021535 0.000342 -0.029932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1146 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1147 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1148 | value="0.409" /&gt; | Configuration field | Sets value to "0.409" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1150 | ixx="0.000630" | Configuration field | Sets ixx to "0.000630". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1151 | ixy="-0.000002" | Configuration field | Sets ixy to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1152 | ixz="0.000115" | Configuration field | Sets ixz to "0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | iyy="0.000596" | Configuration field | Sets iyy to "0.000596". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | iyz="-0.000002" | Configuration field | Sets iyz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1155 | izz="0.000418" /&gt; | Configuration field | Sets izz to "0.000418" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1157 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1158 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1159 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1160 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1161 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1162 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1163 | filename="meshes/left_hip_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1164 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1165 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1166 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1167 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1168 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1169 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1170 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1171 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1172 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1173 | xyz="0.005 0.0 -0.12" | Configuration field | Sets xyz to "0.005 0.0 -0.12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1176 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1177 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1178 | length="0.12" /&gt; | Configuration field | Sets length to "0.12" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1180 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1181 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1182 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1183 | name="left_hip_roll_joint" | Configuration field | Sets name to "left_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1185 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1186 | xyz="0 0.040414 -0.058925" | Configuration field | Sets xyz to "0 0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1187 | rpy="0.2618 0 0" /&gt; | Configuration field | Sets rpy to "0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1188 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1189 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1190 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1191 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1193 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1194 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1195 | lower="-0.575958653" | Configuration field | Sets lower to "-0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1196 | upper="1.535889742" | Configuration field | Sets upper to "1.535889742". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1197 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1198 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1199 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1200 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1201 | name="left_hip_yaw_link"&gt; | Configuration field | Sets name to "left_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1202 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1203 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1204 | xyz="-0.012074 -0.0088744 -0.120867" | Configuration field | Sets xyz to "-0.012074 -0.0088744 -0.120867". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1205 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1207 | value="3.0381" /&gt; | Configuration field | Sets value to "3.0381" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1208 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1209 | ixx="0.022958" | Configuration field | Sets ixx to "0.022958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1210 | ixy="0.000442" | Configuration field | Sets ixy to "0.000442". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1211 | ixz="0.003217" | Configuration field | Sets ixz to "0.003217". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1212 | iyy="0.023323" | Configuration field | Sets iyy to "0.023323". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | iyz="0.002324" | Configuration field | Sets iyz to "0.002324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1214 | izz="0.003711" /&gt; | Configuration field | Sets izz to "0.003711" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1216 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1217 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1218 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1219 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1221 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1222 | filename="meshes/left_hip_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1223 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1224 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1225 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1226 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1227 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1228 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1229 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1230 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1231 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1232 | xyz="-0.025 -0.013 -0.205" | Configuration field | Sets xyz to "-0.025 -0.013 -0.205". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1235 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1236 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1237 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1239 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1240 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1241 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1242 | name="left_hip_yaw_joint" | Configuration field | Sets name to "left_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1243 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1244 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1245 | xyz="0.0052077 0 -0.069095" | Configuration field | Sets xyz to "0.0052077 0 -0.069095". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1246 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1247 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1248 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1250 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1251 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1252 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1253 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1254 | lower="-2.757620218" | Configuration field | Sets lower to "-2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1255 | upper="2.757620218" | Configuration field | Sets upper to "2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1256 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1257 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1258 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1259 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1260 | name="left_knee_pitch_link"&gt; | Configuration field | Sets name to "left_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1261 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1262 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1263 | xyz="0.026976 0.001486 -0.136575" | Configuration field | Sets xyz to "0.026976 0.001486 -0.136575". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1265 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1266 | value="2.7266" /&gt; | Configuration field | Sets value to "2.7266" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1268 | ixx="0.016508" | Configuration field | Sets ixx to "0.016508". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1269 | ixy="-0.000114" | Configuration field | Sets ixy to "-0.000114". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1270 | ixz="-0.001286" | Configuration field | Sets ixz to "-0.001286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1271 | iyy="0.016697" | Configuration field | Sets iyy to "0.016697". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | iyz="0.000509" | Configuration field | Sets iyz to "0.000509". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1273 | izz="0.002297" /&gt; | Configuration field | Sets izz to "0.002297" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1274 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1275 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1276 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1277 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1279 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1280 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1281 | filename="meshes/left_knee_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_knee_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1282 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1283 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1284 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1285 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1286 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1287 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1288 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1289 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1290 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1291 | xyz="0.026 0.0 -0.17" | Configuration field | Sets xyz to "0.026 0.0 -0.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1292 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1293 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1294 | &lt;box | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1295 | size="0.105 0.09 0.17" /&gt; | Configuration field | Sets size to "0.105 0.09 0.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1296 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1297 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1298 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1299 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1300 | name="left_knee_pitch_joint" | Configuration field | Sets name to "left_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1301 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1302 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1303 | xyz="-0.0283 0 -0.20868" | Configuration field | Sets xyz to "-0.0283 0 -0.20868". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1305 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1306 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1307 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1308 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1309 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1310 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1311 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1312 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1313 | upper="2.583087293" | Configuration field | Sets upper to "2.583087293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1314 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1315 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1316 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1317 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1318 | name="left_ankle_pitch_link"&gt; | Configuration field | Sets name to "left_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1320 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1321 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1322 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1323 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1324 | value="0.1274" /&gt; | Configuration field | Sets value to "0.1274" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1325 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1326 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1327 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1328 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1330 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1331 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1332 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1333 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1334 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1335 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1336 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1337 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1338 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1339 | filename="meshes/left_ankle_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1340 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1341 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1342 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1343 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1344 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1345 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1346 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1347 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1348 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1349 | name="left_ankle_pitch_joint" | Configuration field | Sets name to "left_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1350 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1351 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1352 | xyz="0.029576 0 -0.33515" | Configuration field | Sets xyz to "0.029576 0 -0.33515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1353 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1354 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1355 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1356 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1357 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1358 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1359 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1360 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1361 | lower="-0.645771823" | Configuration field | Sets lower to "-0.645771823". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1362 | upper="0.331612558" | Configuration field | Sets upper to "0.331612558". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1363 | effort="132" | Configuration field | Sets effort to "132". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1364 | velocity="16.63996909" /&gt; | Configuration field | Sets velocity to "16.63996909" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1365 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1366 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1367 | name="left_ankle_roll_link"&gt; | Configuration field | Sets name to "left_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1368 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1369 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1370 | xyz="0.028351 -0.000058 -0.012984" | Configuration field | Sets xyz to "0.028351 -0.000058 -0.012984". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1371 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1372 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1373 | value="0.5237" /&gt; | Configuration field | Sets value to "0.5237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1374 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1375 | ixx="0.000274" | Configuration field | Sets ixx to "0.000274". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1376 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1377 | ixz="-0.000088" | Configuration field | Sets ixz to "-0.000088". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1378 | iyy="0.001677" | Configuration field | Sets iyy to "0.001677". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1379 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1380 | izz="0.001766" /&gt; | Configuration field | Sets izz to "0.001766" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1381 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1382 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1383 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1384 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1385 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1386 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1387 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1388 | filename="meshes/left_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1389 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1390 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1391 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1392 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1393 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1394 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1395 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1396 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1397 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1398 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1399 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1400 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1401 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1402 | filename="meshes/left_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1403 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1404 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1405 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1406 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1407 | name="left_ankle_roll_joint" | Configuration field | Sets name to "left_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1408 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1409 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1410 | xyz="0 0 -0.008" | Configuration field | Sets xyz to "0 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1411 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1412 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1413 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1414 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1415 | link="left_ankle_roll_link" /&gt; | Configuration field | Sets link to "left_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1416 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1417 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1418 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1419 | lower="-0.314159265" | Configuration field | Sets lower to "-0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1420 | upper="0.314159265" | Configuration field | Sets upper to "0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1421 | effort="72" | Configuration field | Sets effort to "72". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1422 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1423 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1424 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1425 | name="right_hip_pitch_link"&gt; | Configuration field | Sets name to "right_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1426 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1427 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1428 | xyz="-0.012810 -0.039172 -0.056087" | Configuration field | Sets xyz to "-0.012810 -0.039172 -0.056087". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1429 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1430 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1431 | value="1.4465" /&gt; | Configuration field | Sets value to "1.4465" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1432 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1433 | ixx="0.001481" | Configuration field | Sets ixx to "0.001481". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1434 | ixy="0.000023" | Configuration field | Sets ixy to "0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1435 | ixz="0.000051" | Configuration field | Sets ixz to "0.000051". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1436 | iyy="0.001345" | Configuration field | Sets iyy to "0.001345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1437 | iyz="0.000084" | Configuration field | Sets iyz to "0.000084". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1438 | izz="0.001207" /&gt; | Configuration field | Sets izz to "0.001207" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1439 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1440 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1441 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1442 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1443 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1444 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1445 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1446 | filename="meshes/right_hip_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1447 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1448 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1449 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1450 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1451 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1452 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1453 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1454 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1455 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1456 | xyz="-0.006 -0.040414 -0.058925" | Configuration field | Sets xyz to "-0.006 -0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1457 | rpy="0 1.5707963267948966 0" /&gt; | Configuration field | Sets rpy to "0 1.5707963267948966 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1458 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1459 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1460 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1461 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1462 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1463 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1464 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1465 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1466 | name="right_hip_pitch_joint" | Configuration field | Sets name to "right_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1467 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1468 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1469 | xyz="0 -0.076211 -0.090904" | Configuration field | Sets xyz to "0 -0.076211 -0.090904". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1470 | rpy="0.2618 0 0" /&gt; | Configuration field | Sets rpy to "0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1471 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1472 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1473 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1474 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1475 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1476 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1477 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1478 | lower="-2.932153143" | Configuration field | Sets lower to "-2.932153143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1479 | upper="2.234021443" | Configuration field | Sets upper to "2.234021443". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1480 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1481 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1482 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1483 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1484 | name="right_hip_roll_link"&gt; | Configuration field | Sets name to "right_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1485 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1486 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1487 | xyz="0.021535 -0.000342 -0.029932" | Configuration field | Sets xyz to "0.021535 -0.000342 -0.029932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1488 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1489 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1490 | value="0.409" /&gt; | Configuration field | Sets value to "0.409" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1491 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1492 | ixx="0.000630" | Configuration field | Sets ixx to "0.000630". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1493 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1494 | ixz="0.000115" | Configuration field | Sets ixz to "0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1495 | iyy="0.000596" | Configuration field | Sets iyy to "0.000596". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1496 | iyz="0.000002" | Configuration field | Sets iyz to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1497 | izz="0.000418" /&gt; | Configuration field | Sets izz to "0.000418" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1498 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1499 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1500 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1501 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1502 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1503 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1504 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1505 | filename="meshes/right_hip_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1506 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1507 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1508 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1509 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1510 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1511 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1512 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1513 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1514 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1515 | xyz="0.005 0.0 -0.12" | Configuration field | Sets xyz to "0.005 0.0 -0.12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1516 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1517 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1518 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1519 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1520 | length="0.12" /&gt; | Configuration field | Sets length to "0.12" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1521 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1522 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1523 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1524 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1525 | name="right_hip_roll_joint" | Configuration field | Sets name to "right_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1526 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1527 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1528 | xyz="0 -0.040414 -0.058925" | Configuration field | Sets xyz to "0 -0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1529 | rpy="-0.2618 0 0" /&gt; | Configuration field | Sets rpy to "-0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1530 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1531 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1532 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1533 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1534 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1535 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1536 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1537 | lower="-1.535889742" | Configuration field | Sets lower to "-1.535889742". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1538 | upper="0.575958653" | Configuration field | Sets upper to "0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1539 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1540 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1541 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1542 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1543 | name="right_hip_yaw_link"&gt; | Configuration field | Sets name to "right_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1544 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1545 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1546 | xyz="-0.012074 0.0088744 -0.120867" | Configuration field | Sets xyz to "-0.012074 0.0088744 -0.120867". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1547 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1548 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1549 | value="3.0381" /&gt; | Configuration field | Sets value to "3.0381" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1550 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1551 | ixx="0.022958" | Configuration field | Sets ixx to "0.022958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1552 | ixy="-0.000442" | Configuration field | Sets ixy to "-0.000442". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1553 | ixz="0.003217" | Configuration field | Sets ixz to "0.003217". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1554 | iyy="0.023323" | Configuration field | Sets iyy to "0.023323". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1555 | iyz="-0.002324" | Configuration field | Sets iyz to "-0.002324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1556 | izz="0.003711" /&gt; | Configuration field | Sets izz to "0.003711" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1557 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1558 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1559 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1560 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1561 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1562 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1563 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1564 | filename="meshes/right_hip_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1565 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1566 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1567 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1568 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1569 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1570 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1571 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1572 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1573 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1574 | xyz="-0.025 0.013 -0.205" | Configuration field | Sets xyz to "-0.025 0.013 -0.205". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1575 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1576 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1577 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1578 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1579 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1580 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1581 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1582 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1583 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1584 | name="right_hip_yaw_joint" | Configuration field | Sets name to "right_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1585 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1586 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1587 | xyz="0.0052077 0 -0.069095" | Configuration field | Sets xyz to "0.0052077 0 -0.069095". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1588 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1589 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1590 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1591 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1592 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1593 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1594 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1595 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1596 | lower="-2.757620218" | Configuration field | Sets lower to "-2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1597 | upper="2.757620218" | Configuration field | Sets upper to "2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1598 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1599 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1600 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1601 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1602 | name="right_knee_pitch_link"&gt; | Configuration field | Sets name to "right_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1603 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1604 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1605 | xyz="0.026976 -0.001486 -0.136575" | Configuration field | Sets xyz to "0.026976 -0.001486 -0.136575". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1606 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1607 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1608 | value="2.7266" /&gt; | Configuration field | Sets value to "2.7266" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1609 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1610 | ixx="0.016508" | Configuration field | Sets ixx to "0.016508". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1611 | ixy="0.000114" | Configuration field | Sets ixy to "0.000114". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1612 | ixz="-0.001286" | Configuration field | Sets ixz to "-0.001286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1613 | iyy="0.016697" | Configuration field | Sets iyy to "0.016697". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1614 | iyz="-0.000509" | Configuration field | Sets iyz to "-0.000509". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1615 | izz="0.002297" /&gt; | Configuration field | Sets izz to "0.002297" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1616 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1617 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1618 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1619 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1620 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1621 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1622 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1623 | filename="meshes/right_knee_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_knee_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1624 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1625 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1626 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1627 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1628 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1629 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1630 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1631 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1632 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1633 | xyz="0.026 0.0 -0.17" | Configuration field | Sets xyz to "0.026 0.0 -0.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1634 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1635 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1636 | &lt;box | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1637 | size="0.105 0.09 0.17" /&gt; | Configuration field | Sets size to "0.105 0.09 0.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1638 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1639 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1640 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1641 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1642 | name="right_knee_pitch_joint" | Configuration field | Sets name to "right_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1643 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1644 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1645 | xyz="-0.0283 0 -0.20868" | Configuration field | Sets xyz to "-0.0283 0 -0.20868". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1646 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1647 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1648 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1649 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1650 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1651 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1652 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1653 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1654 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1655 | upper="2.583087293" | Configuration field | Sets upper to "2.583087293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1656 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1657 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1658 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1659 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1660 | name="right_ankle_pitch_link"&gt; | Configuration field | Sets name to "right_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1661 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1662 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1663 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1664 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1665 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1666 | value="0.1274" /&gt; | Configuration field | Sets value to "0.1274" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1667 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1668 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1669 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1670 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1671 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1672 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1673 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1674 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1675 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1676 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1677 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1678 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1679 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1680 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1681 | filename="meshes/right_ankle_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1682 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1683 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1684 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1685 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1686 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1687 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1688 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1689 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1690 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1691 | name="right_ankle_pitch_joint" | Configuration field | Sets name to "right_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1692 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1693 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1694 | xyz="0.029576 0 -0.33515" | Configuration field | Sets xyz to "0.029576 0 -0.33515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1695 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1696 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1697 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1698 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1699 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1700 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1701 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1702 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1703 | lower="-0.645771823" | Configuration field | Sets lower to "-0.645771823". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1704 | upper="0.331612558" | Configuration field | Sets upper to "0.331612558". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1705 | effort="132" | Configuration field | Sets effort to "132". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1706 | velocity="16.63996909" /&gt; | Configuration field | Sets velocity to "16.63996909" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1707 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1708 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1709 | name="right_ankle_roll_link"&gt; | Configuration field | Sets name to "right_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1710 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1711 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1712 | xyz="0.028351 0.000058 -0.012984" | Configuration field | Sets xyz to "0.028351 0.000058 -0.012984". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1713 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1714 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1715 | value="0.5237" /&gt; | Configuration field | Sets value to "0.5237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1716 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1717 | ixx="0.000274" | Configuration field | Sets ixx to "0.000274". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1718 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1719 | ixz="-0.000088" | Configuration field | Sets ixz to "-0.000088". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1720 | iyy="0.001677" | Configuration field | Sets iyy to "0.001677". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1721 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1722 | izz="0.001766" /&gt; | Configuration field | Sets izz to "0.001766" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1723 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1724 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1725 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1726 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1727 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1728 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1729 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1730 | filename="meshes/right_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1731 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1732 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1733 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1734 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1735 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1736 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1737 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1738 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1739 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1740 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1741 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1742 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1743 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1744 | filename="meshes/right_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1745 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1746 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1747 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1748 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1749 | name="right_ankle_roll_joint" | Configuration field | Sets name to "right_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1750 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1751 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1752 | xyz="0 0 -0.008" | Configuration field | Sets xyz to "0 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1753 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1754 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1755 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1756 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1757 | link="right_ankle_roll_link" /&gt; | Configuration field | Sets link to "right_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1758 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1759 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1760 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1761 | lower="-0.314159265" | Configuration field | Sets lower to "-0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1762 | upper="0.314159265" | Configuration field | Sets upper to "0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1763 | effort="72" | Configuration field | Sets effort to "72". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1764 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1765 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1766 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1767 | name="logo"&gt; | Configuration field | Sets name to "logo"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1768 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1769 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1770 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1771 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1772 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1773 | value="0.001" /&gt; | Configuration field | Sets value to "0.001" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1774 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1775 | ixx="0.000001" | Configuration field | Sets ixx to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1776 | ixy="0.00000" | Configuration field | Sets ixy to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1777 | ixz="0.00000" | Configuration field | Sets ixz to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1778 | iyy="0.000001" | Configuration field | Sets iyy to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1779 | iyz="0.00000" | Configuration field | Sets iyz to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1780 | izz="0.000001" /&gt; | Configuration field | Sets izz to "0.000001" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1781 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1782 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1783 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1784 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1785 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1786 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1787 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1788 | filename="meshes/logo.STL" /&gt; | Configuration field | Sets filename to "meshes/logo.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1789 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1790 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1791 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1792 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1793 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1794 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1795 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1796 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1797 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1798 | name="logo" | Configuration field | Sets name to "logo". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1799 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1800 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1801 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1802 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1803 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1804 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1805 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1806 | link="logo" /&gt; | Configuration field | Sets link to "logo" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1807 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1808 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1809 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1810 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1811 | &lt;link name="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1812 | &lt;joint name="head_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1813 | &lt;origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1814 | &lt;parent link="head_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1815 | &lt;child link="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1816 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1817 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1818 | &lt;link name="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1819 | &lt;joint name="waist_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1820 | &lt;origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1821 | &lt;parent link="trunk" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1822 | &lt;child link="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1823 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1824 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1825 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |

<a id="f-680829c6eaa2af"></a>

#### 10.218 Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml

- Package and format — · xml · mode depends on caller. 282 lines.
- Role T2 31dof — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_retarget/launch/human_pose_mujoco.launch.py](part_013.md#f-aafb3d30a808d7), [Booster_T2/tools/t2_corridor_course.py](part_089.md#f-f62d6c87446e24).

**Original source with line numbers**

```xml
    1  <mujoco model="T2_31dof">
    2    <compiler angle="radian" meshdir="meshes/" autolimits="true" />
    3    <option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" />
    4    <default>
    5      <default class="T2_31dof">
    6        <default class="visual">
    7          <geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" />
    8        </default>
    9        <default class="collision">
   10          <geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" />
   11        </default>
   12      </default>
   13    </default>
   14    <asset>
   15      <mesh name="trunk" content_type="model/stl" file="trunk.STL" />
   16      <mesh name="head_yaw_link" content_type="model/stl" file="head_yaw_link.STL" />
   17      <mesh name="head_pitch_link" content_type="model/stl" file="head_pitch_link.STL" />
   18      <mesh name="head_pitch_link_collision" content_type="model/stl" file="head_pitch_link_collision.STL" />
   19      <mesh name="left_shoulder_pitch_link" content_type="model/stl" file="left_shoulder_pitch_link.STL" />
   20      <mesh name="left_shoulder_roll_link" content_type="model/stl" file="left_shoulder_roll_link.STL" />
   21      <mesh name="left_elbow_pitch_link" content_type="model/stl" file="left_elbow_pitch_link.STL" />
   22      <mesh name="left_elbow_yaw_link" content_type="model/stl" file="left_elbow_yaw_link.STL" />
   23      <mesh name="left_wrist_pitch_link" content_type="model/stl" file="left_wrist_pitch_link.STL" />
   24      <mesh name="left_wrist_yaw_link" content_type="model/stl" file="left_wrist_yaw_link.STL" />
   25      <mesh name="left_wrist_roll_link_with_hand" content_type="model/stl" file="left_wrist_roll_link_with_hand.STL" />
   26      <mesh name="left_wrist_roll_link_collision" content_type="model/stl" file="left_wrist_roll_link_collision.STL" />
   27      <mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" />
   28      <mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" />
   29      <mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" />
   30      <mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" />
   31      <mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" />
   32      <mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" />
   33      <mesh name="right_wrist_roll_link_with_hand" content_type="model/stl" file="right_wrist_roll_link_with_hand.STL" />
   34      <mesh name="right_wrist_roll_link_collision" content_type="model/stl" file="right_wrist_roll_link_collision.STL" />
   35      <mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" />
   36      <mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" />
   37      <mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" />
   38      <mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" />
   39      <mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" />
   40      <mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" />
   41      <mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" />
   42      <mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" />
   43      <mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" />
   44      <mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" />
   45      <mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" />
   46      <mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" />
   47      <mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" />
   48      <mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" />
   49      <mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" />
   50      <mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" />
   51      <mesh name="logo" content_type="model/stl" file="logo.STL" />
   52      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" />
   53      <texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" />
   54      <material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" />
   55    </asset>
   56    <worldbody>
   57      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   58      <geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" />
   59      <body name="trunk" pos="0 0 0.979">
   60        <inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" />
   61        <site name="imu" size="0.01" pos="0.0 0.0 0.0" />
   62        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" />
   63        <geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" />
   64        <geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" />
   65        <geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" />
   66        <body name="head_yaw_link" pos="0.0537 0 0.2174">
   67          <inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" />
   68          <joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" />
   69          <geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" />
   70          <body name="head_pitch_link" pos="0 0 0.08506">
   71            <inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" />
   72            <joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" />
   73            <geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" />
   74            <geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" />
   75          </body>
   76        </body>
   77        <body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0">
   78          <inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
   79          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
   80          <geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
   81          <body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0">
   82            <inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
   83            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
   84            <geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
   85            <body name="left_elbow_pitch_link" pos="0.00662 0.1084 0">
   86              <inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
   87              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
   88              <geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
   89              <geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" />
   90              <body name="left_elbow_yaw_link" pos="0.0059 0.109 0">
   91                <inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
   92                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" />
   93                <geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
   94                <geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
   95                <body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0">
   96                  <inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
   97                  <joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
   98                  <geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
   99                  <geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  100                  <body name="left_wrist_yaw_link" pos="0 0.118 0">
  101                    <inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  102                    <joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" />
  103                    <geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  104                    <body name="left_wrist_roll_link">
  105                      <inertial pos="0.004576 0.075222 -0.003233" quat="0.490032 0.483338 -0.552255 0.47039" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" />
  106                      <joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" />
  107                      <geom class="visual" mesh="left_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" />
  108                      <geom name="left_wrist_roll_link_collision" class="collision" type="mesh" mesh="left_wrist_roll_link_collision" />
  109                    </body>
  110                  </body>
  111                </body>
  112              </body>
  113            </body>
  114          </body>
  115        </body>
  116        <body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0">
  117          <inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  118          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  119          <geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  120          <body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0">
  121            <inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  122            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  123            <geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  124            <body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0">
  125              <inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  126              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  127              <geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  128              <geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" />
  129              <body name="right_elbow_yaw_link" pos="0.0059 -0.109 0">
  130                <inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  131                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" />
  132                <geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  133                <geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  134                <body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0">
  135                  <inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  136                  <joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  137                  <geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  138                  <geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  139                  <body name="right_wrist_yaw_link" pos="0 -0.118 0">
  140                    <inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  141                    <joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" />
  142                    <geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  143                    <body name="right_wrist_roll_link">
  144                      <inertial pos="0.004576 -0.075222 -0.003233" quat="0.483338 0.490032 -0.47039 0.552255" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" />
  145                      <joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" />
  146                      <geom class="visual" mesh="right_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" />
  147                      <geom name="right_wrist_roll_link_collision" class="collision" type="mesh" mesh="right_wrist_roll_link_collision" />
  148                    </body>
  149                  </body>
  150                </body>
  151              </body>
  152            </body>
  153          </body>
  154        </body>
  155        <body name="waist_pitch_link" pos="0.0583 0 -0.0745">
  156          <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  157          <joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" />
  158          <geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" />
  159          <body name="waist_roll_link" pos="0.0027 0 -0.008">
  160            <inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" />
  161            <joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" />
  162            <geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  163            <body name="waist_yaw_link" pos="0 0 -0.0832">
  164              <inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" />
  165              <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" />
  166              <geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" />
  167              <geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" />
  168              <body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0">
  169                <inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  170                <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  171                <geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  172                <geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  173                <body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0">
  174                  <inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  175                  <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" />
  176                  <geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  177                  <geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  178                  <body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095">
  179                    <inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  180                    <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  181                    <geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  182                    <geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" />
  183                    <body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868">
  184                      <inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  185                      <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  186                      <geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  187                      <geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  188                      <body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515">
  189                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  190                        <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" actuatorfrcrange="-132 132" armature="0.0358941096" />
  191                        <geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  192                        <body name="left_ankle_roll_link" pos="0 0 -0.008">
  193                          <inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  194                          <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  195                          <geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  196                          <geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  197                        </body>
  198                      </body>
  199                    </body>
  200                  </body>
  201                </body>
  202              </body>
  203              <body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0">
  204                <inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  205                <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  206                <geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  207                <geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  208                <body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0">
  209                  <inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  210                  <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" />
  211                  <geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  212                  <geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  213                  <body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095">
  214                    <inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  215                    <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  216                    <geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  217                    <geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" />
  218                    <body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868">
  219                      <inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  220                      <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  221                      <geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  222                      <geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  223                      <body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515">
  224                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  225                        <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" actuatorfrcrange="-132 132" armature="0.0358941096" />
  226                        <geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  227                        <body name="right_ankle_roll_link" pos="0 0 -0.008">
  228                          <inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  229                          <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  230                          <geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  231                          <geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  232                        </body>
  233                      </body>
  234                    </body>
  235                  </body>
  236                </body>
  237              </body>
  238            </body>
  239          </body>
  240        </body>
  241      </body>
  242    </worldbody>
  243    <actuator>
  244      <motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  245      <motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  246      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  247      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  248      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  249      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  250      <motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  251      <motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  252      <motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  253      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  254      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  255      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  256      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  257      <motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  258      <motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  259      <motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  260      <motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" />
  261      <motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" />
  262      <motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  263      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  264      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  265      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  266      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  267      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  268      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  269      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  270      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  271      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  272      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  273      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  274      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  275    </actuator>
  276    <sensor>
  277      <framepos name="position" objtype="site" noise="0.001" objname="imu" />
  278      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  279      <velocimeter name="linear-velocity" site="imu" noise="0.001" />
  280      <gyro name="angular-velocity" site="imu" noise="0.1" />
  281    </sensor>
  282  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;mujoco model="T2_31dof"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 2 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true" /&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 3 | &lt;option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" /&gt; | Markup element | Defines or closes the option element. | Parsed by the owning manifest, model or markup loader. | option |
| 4 | &lt;default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 5 | &lt;default class="T2_31dof"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 6 | &lt;default class="visual"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 7 | &lt;geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 8 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 9 | &lt;default class="collision"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 10 | &lt;geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 11 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 12 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 13 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 14 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 15 | &lt;mesh name="trunk" content_type="model/stl" file="trunk.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="head_yaw_link" content_type="model/stl" file="head_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="head_pitch_link" content_type="model/stl" file="head_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="head_pitch_link_collision" content_type="model/stl" file="head_pitch_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="left_shoulder_pitch_link" content_type="model/stl" file="left_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="left_shoulder_roll_link" content_type="model/stl" file="left_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="left_elbow_pitch_link" content_type="model/stl" file="left_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="left_elbow_yaw_link" content_type="model/stl" file="left_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="left_wrist_pitch_link" content_type="model/stl" file="left_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="left_wrist_yaw_link" content_type="model/stl" file="left_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="left_wrist_roll_link_with_hand" content_type="model/stl" file="left_wrist_roll_link_with_hand.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="left_wrist_roll_link_collision" content_type="model/stl" file="left_wrist_roll_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="right_wrist_roll_link_with_hand" content_type="model/stl" file="right_wrist_roll_link_with_hand.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;mesh name="right_wrist_roll_link_collision" content_type="model/stl" file="right_wrist_roll_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 35 | &lt;mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 36 | &lt;mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | &lt;mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 38 | &lt;mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 39 | &lt;mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 40 | &lt;mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 41 | &lt;mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 42 | &lt;mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 43 | &lt;mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 44 | &lt;mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 45 | &lt;mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 46 | &lt;mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 47 | &lt;mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 48 | &lt;mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 49 | &lt;mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 50 | &lt;mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 51 | &lt;mesh name="logo" content_type="model/stl" file="logo.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 52 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 53 | &lt;texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 54 | &lt;material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" /&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 55 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 56 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 57 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 58 | &lt;geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 59 | &lt;body name="trunk" pos="0 0 0.979"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 60 | &lt;inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 61 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 62 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 63 | &lt;geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 64 | &lt;geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 65 | &lt;geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 66 | &lt;body name="head_yaw_link" pos="0.0537 0 0.2174"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 67 | &lt;inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 68 | &lt;joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 69 | &lt;geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 70 | &lt;body name="head_pitch_link" pos="0 0 0.08506"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 71 | &lt;inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 72 | &lt;joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 73 | &lt;geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 74 | &lt;geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 75 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 76 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 77 | &lt;body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 78 | &lt;inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 79 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 80 | &lt;geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 81 | &lt;body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 82 | &lt;inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 83 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 84 | &lt;geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 85 | &lt;body name="left_elbow_pitch_link" pos="0.00662 0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 86 | &lt;inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 87 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 88 | &lt;geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 90 | &lt;body name="left_elbow_yaw_link" pos="0.0059 0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 92 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 93 | &lt;geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 94 | &lt;geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 95 | &lt;body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 96 | &lt;inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 97 | &lt;joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 98 | &lt;geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 100 | &lt;body name="left_wrist_yaw_link" pos="0 0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 101 | &lt;inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 102 | &lt;joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 103 | &lt;geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 104 | &lt;body name="left_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 105 | &lt;inertial pos="0.004576 0.075222 -0.003233" quat="0.490032 0.483338 -0.552255 0.47039" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 106 | &lt;joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 107 | &lt;geom class="visual" mesh="left_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 108 | &lt;geom name="left_wrist_roll_link_collision" class="collision" type="mesh" mesh="left_wrist_roll_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 109 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 111 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 112 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 113 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 114 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 116 | &lt;body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 117 | &lt;inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 118 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 119 | &lt;geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 120 | &lt;body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 121 | &lt;inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 122 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 123 | &lt;geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 125 | &lt;inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 126 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 127 | &lt;geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 128 | &lt;geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 129 | &lt;body name="right_elbow_yaw_link" pos="0.0059 -0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 130 | &lt;inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 131 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 132 | &lt;geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 133 | &lt;geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 134 | &lt;body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 135 | &lt;inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 136 | &lt;joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 137 | &lt;geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 138 | &lt;geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 139 | &lt;body name="right_wrist_yaw_link" pos="0 -0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 140 | &lt;inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 141 | &lt;joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 142 | &lt;geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 143 | &lt;body name="right_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 144 | &lt;inertial pos="0.004576 -0.075222 -0.003233" quat="0.483338 0.490032 -0.47039 0.552255" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 145 | &lt;joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 146 | &lt;geom class="visual" mesh="right_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 147 | &lt;geom name="right_wrist_roll_link_collision" class="collision" type="mesh" mesh="right_wrist_roll_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 148 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 149 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 150 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 151 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 152 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 153 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 154 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 155 | &lt;body name="waist_pitch_link" pos="0.0583 0 -0.0745"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 156 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 157 | &lt;joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 158 | &lt;geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 159 | &lt;body name="waist_roll_link" pos="0.0027 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 160 | &lt;inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 161 | &lt;joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 162 | &lt;geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 163 | &lt;body name="waist_yaw_link" pos="0 0 -0.0832"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 164 | &lt;inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 165 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 166 | &lt;geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 167 | &lt;geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 168 | &lt;body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 169 | &lt;inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 170 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 171 | &lt;geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 172 | &lt;geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 173 | &lt;body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 176 | &lt;geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 177 | &lt;geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 178 | &lt;body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 179 | &lt;inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 180 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 181 | &lt;geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 182 | &lt;geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 183 | &lt;body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 184 | &lt;inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 185 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 186 | &lt;geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 187 | &lt;geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 188 | &lt;body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 189 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 190 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 191 | &lt;geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 192 | &lt;body name="left_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 193 | &lt;inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 194 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 195 | &lt;geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 196 | &lt;geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 197 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 198 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 199 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 200 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 201 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 202 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 203 | &lt;body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 204 | &lt;inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 205 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 206 | &lt;geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 207 | &lt;geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 208 | &lt;body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 209 | &lt;inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 210 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 211 | &lt;geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 212 | &lt;geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 213 | &lt;body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 214 | &lt;inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 215 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 216 | &lt;geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 217 | &lt;geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 218 | &lt;body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 219 | &lt;inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 220 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 221 | &lt;geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 222 | &lt;geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 223 | &lt;body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 224 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 225 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 226 | &lt;geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 227 | &lt;body name="right_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 228 | &lt;inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 229 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 230 | &lt;geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 231 | &lt;geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 232 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 233 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 234 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 235 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 236 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 237 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 238 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 239 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 240 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 241 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 242 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 243 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 244 | &lt;motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 245 | &lt;motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 246 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 247 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 248 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 249 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 250 | &lt;motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 251 | &lt;motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 252 | &lt;motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 253 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 254 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 255 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 256 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 257 | &lt;motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 258 | &lt;motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 259 | &lt;motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 260 | &lt;motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 261 | &lt;motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 262 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 263 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 264 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 265 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 266 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 267 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 268 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 269 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 270 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 271 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 272 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 273 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 274 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 275 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 276 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 277 | &lt;framepos name="position" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framepos element. | Parsed by the owning manifest, model or markup loader. | framepos |
| 278 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 279 | &lt;velocimeter name="linear-velocity" site="imu" noise="0.001" /&gt; | Markup element | Defines or closes the velocimeter element. | Parsed by the owning manifest, model or markup loader. | velocimeter |
| 280 | &lt;gyro name="angular-velocity" site="imu" noise="0.1" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 281 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 282 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

<a id="f-a61a1f0fda089d"></a>

#### 10.219 Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof_parallel.xml

- Package and format — · xml · mode depends on caller. 368 lines.
- Role T2 31dof parallel — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <mujoco model="T2_31dof_parallel">
    2    <compiler angle="radian" meshdir="meshes/" autolimits="true" />
    3    <option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" />
    4    <default>
    5      <default class="T2_31dof">
    6        <default class="visual">
    7          <geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" />
    8        </default>
    9        <default class="collision">
   10          <geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" />
   11        </default>
   12      </default>
   13    </default>
   14    <asset>
   15      <mesh name="trunk" content_type="model/stl" file="trunk.STL" />
   16      <mesh name="head_yaw_link" content_type="model/stl" file="head_yaw_link.STL" />
   17      <mesh name="head_pitch_link" content_type="model/stl" file="head_pitch_link.STL" />
   18      <mesh name="head_pitch_link_collision" content_type="model/stl" file="head_pitch_link_collision.STL" />
   19      <mesh name="left_shoulder_pitch_link" content_type="model/stl" file="left_shoulder_pitch_link.STL" />
   20      <mesh name="left_shoulder_roll_link" content_type="model/stl" file="left_shoulder_roll_link.STL" />
   21      <mesh name="left_elbow_pitch_link" content_type="model/stl" file="left_elbow_pitch_link.STL" />
   22      <mesh name="left_elbow_yaw_link" content_type="model/stl" file="left_elbow_yaw_link.STL" />
   23      <mesh name="left_wrist_pitch_link" content_type="model/stl" file="left_wrist_pitch_link.STL" />
   24      <mesh name="left_wrist_yaw_link" content_type="model/stl" file="left_wrist_yaw_link.STL" />
   25      <mesh name="left_wrist_roll_link_with_hand" content_type="model/stl" file="left_wrist_roll_link_with_hand.STL" />
   26      <mesh name="left_wrist_roll_link_collision" content_type="model/stl" file="left_wrist_roll_link_collision.STL" />
   27      <mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" />
   28      <mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" />
   29      <mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" />
   30      <mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" />
   31      <mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" />
   32      <mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" />
   33      <mesh name="right_wrist_roll_link_with_hand" content_type="model/stl" file="right_wrist_roll_link_with_hand.STL" />
   34      <mesh name="right_wrist_roll_link_collision" content_type="model/stl" file="right_wrist_roll_link_collision.STL" />
   35      <mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" />
   36      <mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" />
   37      <mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" />
   38      <mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" />
   39      <mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" />
   40      <mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" />
   41      <mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" />
   42      <mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" />
   43      <mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" />
   44      <mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" />
   45      <mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" />
   46      <mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" />
   47      <mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" />
   48      <mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" />
   49      <mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" />
   50      <mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" />
   51      <mesh name="logo" content_type="model/stl" file="logo.STL" />
   52      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" />
   53      <texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" />
   54      <material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" />
   55    </asset>
   56    <worldbody>
   57      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   58      <geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" />
   59      <body name="trunk" pos="0 0 0.979">
   60        <inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" />
   61        <site name="imu" size="0.01" pos="0.0 0.0 0.0" />
   62        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" />
   63        <geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" />
   64        <geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" />
   65        <geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" />
   66        <body name="head_yaw_link" pos="0.0537 0 0.2174">
   67          <inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" />
   68          <joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" />
   69          <geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" />
   70          <body name="head_pitch_link" pos="0 0 0.08506">
   71            <inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" />
   72            <joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" />
   73            <geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" />
   74            <geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" />
   75          </body>
   76        </body>
   77        <body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0">
   78          <inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
   79          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
   80          <geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
   81          <body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0">
   82            <inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
   83            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
   84            <geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
   85            <body name="left_elbow_pitch_link" pos="0.00662 0.1084 0">
   86              <inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
   87              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
   88              <geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
   89              <geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" />
   90              <body name="left_elbow_yaw_link" pos="0.0059 0.109 0">
   91                <inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
   92                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" />
   93                <geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
   94                <geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
   95                <body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0">
   96                  <inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
   97                  <joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
   98                  <geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
   99                  <geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  100                  <body name="left_wrist_yaw_link" pos="0 0.118 0">
  101                    <inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  102                    <joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" />
  103                    <geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  104                    <body name="left_wrist_roll_link">
  105                      <inertial pos="0.004576 0.075222 -0.003233" quat="0.490032 0.483338 -0.552255 0.47039" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" />
  106                      <joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" />
  107                      <geom class="visual" mesh="left_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" />
  108                      <geom name="left_wrist_roll_link_collision" class="collision" type="mesh" mesh="left_wrist_roll_link_collision" />
  109                    </body>
  110                  </body>
  111                </body>
  112              </body>
  113            </body>
  114          </body>
  115        </body>
  116        <body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0">
  117          <inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  118          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  119          <geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  120          <body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0">
  121            <inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  122            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  123            <geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  124            <body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0">
  125              <inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  126              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  127              <geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  128              <geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" />
  129              <body name="right_elbow_yaw_link" pos="0.0059 -0.109 0">
  130                <inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  131                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" />
  132                <geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  133                <geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  134                <body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0">
  135                  <inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  136                  <joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  137                  <geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  138                  <geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  139                  <body name="right_wrist_yaw_link" pos="0 -0.118 0">
  140                    <inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  141                    <joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" />
  142                    <geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  143                    <body name="right_wrist_roll_link">
  144                      <inertial pos="0.004576 -0.075222 -0.003233" quat="0.483338 0.490032 -0.47039 0.552255" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" />
  145                      <joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" />
  146                      <geom class="visual" mesh="right_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" />
  147                      <geom name="right_wrist_roll_link_collision" class="collision" type="mesh" mesh="right_wrist_roll_link_collision" />
  148                    </body>
  149                  </body>
  150                </body>
  151              </body>
  152            </body>
  153          </body>
  154        </body>
  155        <body name="waist_pitch_link" pos="0.0583 0 -0.0745">
  156          <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  157          <joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" damping="0.2" />
  158          <geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" />
  159          <body name="waist_roll_link" pos="0.0027 0 -0.008">
  160            <inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" />
  161            <joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" damping="0.2" />
  162            <geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  163            <body name="waist_yaw_link" pos="0 0 -0.0832">
  164              <inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" />
  165              <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" />
  166              <geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" />
  167              <geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" />
  168              <body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0">
  169                <inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  170                <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  171                <geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  172                <geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  173                <body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0">
  174                  <inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  175                  <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" />
  176                  <geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  177                  <geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  178                  <body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095">
  179                    <inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  180                    <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  181                    <geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  182                    <geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" />
  183                    <body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868">
  184                      <inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  185                      <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  186                      <geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  187                      <geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  188                      <body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515">
  189                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  190                        <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" damping="0.2" />
  191                        <geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  192                        <body name="left_ankle_roll_link" pos="0 0 -0.008">
  193                          <inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  194                          <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" damping="0.2" />
  195                          <geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  196                          <geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  197                          <site name="left_ankle_a_anchor" pos="0.0285 0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" />
  198                          <site name="left_ankle_b_anchor" pos="0.0285 -0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" />
  199                        </body>
  200                      </body>
  201                      <body name="left_ankle_drive_a_body" pos="0.05496 0 -0.16215">
  202                        <inertial pos="0 0.0123638598782 -0.00183982850075" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  203                        <joint name="left_ankle_drive_a_joint" type="hinge" axis="1 0 0" range="-1.30562114071 1.32903657133" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  204                        <geom type="capsule" fromto="0 0 0 0 0.0247277197564 -0.00367965700149" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  205                        <site name="left_ankle_drive_a_tip" pos="0 0.0247277197564 -0.00367965700149" size="0.004" rgba="0.85 0.35 0.25 1" />
  206                        <body name="left_ankle_rod_a" pos="0 0.0247277197564 -0.00367965700149">
  207                          <inertial pos="0.001558 -0.0036138598782 -0.0861601714993" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  208                          <joint name="left_ankle_rod_a_ball" type="ball" damping="0.01" />
  209                          <geom type="capsule" fromto="0 0 0 0.003116 -0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  210                          <site name="left_ankle_rod_a_end" pos="0.003116 -0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" />
  211                        </body>
  212                      </body>
  213                      <body name="left_ankle_drive_b_body" pos="0.05496 0 -0.09515">
  214                        <inertial pos="0 -0.0123675592057 -0.00181479455926" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  215                        <joint name="left_ankle_drive_b_joint" type="hinge" axis="1 0 0" range="-1.33528922709 1.35677781488" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  216                        <geom type="capsule" fromto="0 0 0 0 -0.0247351184115 -0.00362958911851" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  217                        <site name="left_ankle_drive_b_tip" pos="0 -0.0247351184115 -0.00362958911851" size="0.004" rgba="0.25 0.45 0.85 1" />
  218                        <body name="left_ankle_rod_b" pos="0 -0.0247351184115 -0.00362958911851">
  219                          <inertial pos="0.001558 0.00361755920575 -0.119685205441" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  220                          <joint name="left_ankle_rod_b_ball" type="ball" damping="0.01" />
  221                          <geom type="capsule" fromto="0 0 0 0.003116 0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  222                          <site name="left_ankle_rod_b_end" pos="0.003116 0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" />
  223                        </body>
  224                      </body>
  225                    </body>
  226                  </body>
  227                </body>
  228              </body>
  229              <body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0">
  230                <inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  231                <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  232                <geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  233                <geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  234                <body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0">
  235                  <inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  236                  <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" />
  237                  <geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  238                  <geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  239                  <body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095">
  240                    <inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  241                    <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  242                    <geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  243                    <geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" />
  244                    <body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868">
  245                      <inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  246                      <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  247                      <geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  248                      <geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  249                      <body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515">
  250                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  251                        <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" damping="0.2" />
  252                        <geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  253                        <body name="right_ankle_roll_link" pos="0 0 -0.008">
  254                          <inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  255                          <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" damping="0.2" />
  256                          <geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  257                          <geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  258                          <site name="right_ankle_a_anchor" pos="0.0285 -0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" />
  259                          <site name="right_ankle_b_anchor" pos="0.0285 0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" />
  260                        </body>
  261                      </body>
  262                      <body name="right_ankle_drive_a_body" pos="0.05496 0 -0.16215">
  263                        <inertial pos="0 -0.0123638598782 -0.00183982850075" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  264                        <joint name="right_ankle_drive_a_joint" type="hinge" axis="1 0 0" range="-1.32903658263 1.30562114074" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  265                        <geom type="capsule" fromto="0 0 0 0 -0.0247277197564 -0.00367965700149" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  266                        <site name="right_ankle_drive_a_tip" pos="0 -0.0247277197564 -0.00367965700149" size="0.004" rgba="0.85 0.35 0.25 1" />
  267                        <body name="right_ankle_rod_a" pos="0 -0.0247277197564 -0.00367965700149">
  268                          <inertial pos="0.001558 0.0036138598782 -0.0861601714993" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  269                          <joint name="right_ankle_rod_a_ball" type="ball" damping="0.01" />
  270                          <geom type="capsule" fromto="0 0 0 0.003116 0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  271                          <site name="right_ankle_rod_a_end" pos="0.003116 0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" />
  272                        </body>
  273                      </body>
  274                      <body name="right_ankle_drive_b_body" pos="0.05496 0 -0.09515">
  275                        <inertial pos="0 0.0123675592057 -0.00181479455926" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  276                        <joint name="right_ankle_drive_b_joint" type="hinge" axis="1 0 0" range="-1.35677781466 1.33528920965" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  277                        <geom type="capsule" fromto="0 0 0 0 0.0247351184115 -0.00362958911851" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  278                        <site name="right_ankle_drive_b_tip" pos="0 0.0247351184115 -0.00362958911851" size="0.004" rgba="0.25 0.45 0.85 1" />
  279                        <body name="right_ankle_rod_b" pos="0 0.0247351184115 -0.00362958911851">
  280                          <inertial pos="0.001558 -0.00361755920575 -0.119685205441" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  281                          <joint name="right_ankle_rod_b_ball" type="ball" damping="0.01" />
  282                          <geom type="capsule" fromto="0 0 0 0.003116 -0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  283                          <site name="right_ankle_rod_b_end" pos="0.003116 -0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" />
  284                        </body>
  285                      </body>
  286                    </body>
  287                  </body>
  288                </body>
  289              </body>
  290            </body>
  291            <site name="waist_a_anchor" pos="0.024 -0.0305 -0.001" size="0.004" rgba="0.1 0.8 0.1 1" />
  292            <site name="waist_b_anchor" pos="0.024 0.0305 -0.001" size="0.004" rgba="0.1 0.8 0.1 1" />
  293          </body>
  294        </body>
  295        <body name="waist_drive_a_body" pos="0.08375 -0.048 -0.0292">
  296          <inertial pos="0 0.0108606774615 -0.00174518912375" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  297          <joint name="waist_drive_a_joint" type="hinge" axis="1 0 0" range="-1.12745802302 1.77778248507" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  298          <geom type="capsule" fromto="0 0 0 0 0.021721354923 -0.00349037824749" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  299          <site name="waist_drive_a_tip" pos="0 0.021721354923 -0.00349037824749" size="0.004" rgba="0.85 0.35 0.25 1" />
  300          <body name="waist_rod_a" pos="0 0.021721354923 -0.00349037824749">
  301            <inertial pos="0.000625 -0.00211067746148 -0.0254048108763" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  302            <joint name="waist_rod_a_ball" type="ball" damping="0.01" />
  303            <geom type="capsule" fromto="0 0 0 0.00125 -0.00422135492297 -0.0508096217525" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" />
  304            <site name="waist_rod_a_end" pos="0.00125 -0.00422135492297 -0.0508096217525" size="0.004" rgba="0.85 0.35 0.25 1" />
  305          </body>
  306        </body>
  307        <body name="waist_drive_b_body" pos="0.08375 0.048 -0.0292">
  308          <inertial pos="0 -0.0108606774615 -0.00174518912375" mass="0.03" diaginertia="2e-05 2e-05 2e-05" />
  309          <joint name="waist_drive_b_joint" type="hinge" axis="1 0 0" range="-1.77778246273 1.12745786145" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" />
  310          <geom type="capsule" fromto="0 0 0 0 -0.021721354923 -0.00349037824749" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  311          <site name="waist_drive_b_tip" pos="0 -0.021721354923 -0.00349037824749" size="0.004" rgba="0.25 0.45 0.85 1" />
  312          <body name="waist_rod_b" pos="0 -0.021721354923 -0.00349037824749">
  313            <inertial pos="0.000625 0.00211067746148 -0.0254048108763" mass="0.02" diaginertia="1e-05 1e-05 1e-05" />
  314            <joint name="waist_rod_b_ball" type="ball" damping="0.01" />
  315            <geom type="capsule" fromto="0 0 0 0.00125 0.00422135492297 -0.0508096217525" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" />
  316            <site name="waist_rod_b_end" pos="0.00125 0.00422135492297 -0.0508096217525" size="0.004" rgba="0.25 0.45 0.85 1" />
  317          </body>
  318        </body>
  319      </body>
  320    </worldbody>
  321    <equality>
  322      <connect name="waist_a_loop" site1="waist_rod_a_end" site2="waist_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  323      <connect name="waist_b_loop" site1="waist_rod_b_end" site2="waist_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  324      <connect name="left_ankle_a_loop" site1="left_ankle_rod_a_end" site2="left_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  325      <connect name="left_ankle_b_loop" site1="left_ankle_rod_b_end" site2="left_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  326      <connect name="right_ankle_a_loop" site1="right_ankle_rod_a_end" site2="right_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  327      <connect name="right_ankle_b_loop" site1="right_ankle_rod_b_end" site2="right_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" />
  328    </equality>
  329    <actuator>
  330      <motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  331      <motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  332      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  333      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  334      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  335      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  336      <motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  337      <motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  338      <motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  339      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  340      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  341      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  342      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  343      <motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  344      <motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  345      <motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  346      <motor name="waist_drive_a_joint" joint="waist_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  347      <motor name="waist_drive_b_joint" joint="waist_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  348      <motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  349      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  350      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  351      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  352      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  353      <motor name="left_ankle_drive_a_joint" joint="left_ankle_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  354      <motor name="left_ankle_drive_b_joint" joint="left_ankle_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  355      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  356      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  357      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  358      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  359      <motor name="right_ankle_drive_a_joint" joint="right_ankle_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  360      <motor name="right_ankle_drive_b_joint" joint="right_ankle_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  361    </actuator>
  362    <sensor>
  363      <framepos name="position" objtype="site" noise="0.001" objname="imu" />
  364      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  365      <velocimeter name="linear-velocity" site="imu" noise="0.001" />
  366      <gyro name="angular-velocity" site="imu" noise="0.1" />
  367    </sensor>
  368  </mujoco>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;mujoco model="T2_31dof_parallel"&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |
| 2 | &lt;compiler angle="radian" meshdir="meshes/" autolimits="true" /&gt; | Markup element | Defines or closes the compiler element. | Parsed by the owning manifest, model or markup loader. | compiler |
| 3 | &lt;option timestep="0.001" tolerance="1e-6" impratio="10" solver="Newton" /&gt; | Markup element | Defines or closes the option element. | Parsed by the owning manifest, model or markup loader. | option |
| 4 | &lt;default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 5 | &lt;default class="T2_31dof"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 6 | &lt;default class="visual"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 7 | &lt;geom group="1" type="mesh" density="0" contype="0" conaffinity="0" rgba="0.75294 0.75294 0.75294 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 8 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 9 | &lt;default class="collision"&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 10 | &lt;geom group="3" contype="1" conaffinity="1" rgba="0.4549 0.7294 0.9569 0.9" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 11 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 12 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 13 | &lt;/default&gt; | Markup element | Defines or closes the default element. | Parsed by the owning manifest, model or markup loader. | default |
| 14 | &lt;asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 15 | &lt;mesh name="trunk" content_type="model/stl" file="trunk.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 16 | &lt;mesh name="head_yaw_link" content_type="model/stl" file="head_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 17 | &lt;mesh name="head_pitch_link" content_type="model/stl" file="head_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 18 | &lt;mesh name="head_pitch_link_collision" content_type="model/stl" file="head_pitch_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 19 | &lt;mesh name="left_shoulder_pitch_link" content_type="model/stl" file="left_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 20 | &lt;mesh name="left_shoulder_roll_link" content_type="model/stl" file="left_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 21 | &lt;mesh name="left_elbow_pitch_link" content_type="model/stl" file="left_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 22 | &lt;mesh name="left_elbow_yaw_link" content_type="model/stl" file="left_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 23 | &lt;mesh name="left_wrist_pitch_link" content_type="model/stl" file="left_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 24 | &lt;mesh name="left_wrist_yaw_link" content_type="model/stl" file="left_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 25 | &lt;mesh name="left_wrist_roll_link_with_hand" content_type="model/stl" file="left_wrist_roll_link_with_hand.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="left_wrist_roll_link_collision" content_type="model/stl" file="left_wrist_roll_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="right_wrist_roll_link_with_hand" content_type="model/stl" file="right_wrist_roll_link_with_hand.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;mesh name="right_wrist_roll_link_collision" content_type="model/stl" file="right_wrist_roll_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 35 | &lt;mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 36 | &lt;mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | &lt;mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 38 | &lt;mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 39 | &lt;mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 40 | &lt;mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 41 | &lt;mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 42 | &lt;mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 43 | &lt;mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 44 | &lt;mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 45 | &lt;mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 46 | &lt;mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 47 | &lt;mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 48 | &lt;mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 49 | &lt;mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 50 | &lt;mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 51 | &lt;mesh name="logo" content_type="model/stl" file="logo.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 52 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 53 | &lt;texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 54 | &lt;material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" /&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 55 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 56 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 57 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 58 | &lt;geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 59 | &lt;body name="trunk" pos="0 0 0.979"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 60 | &lt;inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 61 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 62 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 63 | &lt;geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 64 | &lt;geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 65 | &lt;geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 66 | &lt;body name="head_yaw_link" pos="0.0537 0 0.2174"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 67 | &lt;inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 68 | &lt;joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 69 | &lt;geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 70 | &lt;body name="head_pitch_link" pos="0 0 0.08506"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 71 | &lt;inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 72 | &lt;joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 73 | &lt;geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 74 | &lt;geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 75 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 76 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 77 | &lt;body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 78 | &lt;inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 79 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 80 | &lt;geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 81 | &lt;body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 82 | &lt;inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 83 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 84 | &lt;geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 85 | &lt;body name="left_elbow_pitch_link" pos="0.00662 0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 86 | &lt;inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 87 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 88 | &lt;geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 90 | &lt;body name="left_elbow_yaw_link" pos="0.0059 0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 92 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 93 | &lt;geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 94 | &lt;geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 95 | &lt;body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 96 | &lt;inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 97 | &lt;joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 98 | &lt;geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 100 | &lt;body name="left_wrist_yaw_link" pos="0 0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 101 | &lt;inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 102 | &lt;joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 103 | &lt;geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 104 | &lt;body name="left_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 105 | &lt;inertial pos="0.004576 0.075222 -0.003233" quat="0.490032 0.483338 -0.552255 0.47039" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 106 | &lt;joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 107 | &lt;geom class="visual" mesh="left_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 108 | &lt;geom name="left_wrist_roll_link_collision" class="collision" type="mesh" mesh="left_wrist_roll_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 109 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 111 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 112 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 113 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 114 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 116 | &lt;body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 117 | &lt;inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 118 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 119 | &lt;geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 120 | &lt;body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 121 | &lt;inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 122 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 123 | &lt;geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 125 | &lt;inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 126 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 127 | &lt;geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 128 | &lt;geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 129 | &lt;body name="right_elbow_yaw_link" pos="0.0059 -0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 130 | &lt;inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 131 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 132 | &lt;geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 133 | &lt;geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 134 | &lt;body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 135 | &lt;inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 136 | &lt;joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 137 | &lt;geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 138 | &lt;geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 139 | &lt;body name="right_wrist_yaw_link" pos="0 -0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 140 | &lt;inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 141 | &lt;joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 142 | &lt;geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 143 | &lt;body name="right_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 144 | &lt;inertial pos="0.004576 -0.075222 -0.003233" quat="0.483338 0.490032 -0.47039 0.552255" mass="0.42548" diaginertia="0.00101755 0.000904256 0.000294195" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 145 | &lt;joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 146 | &lt;geom class="visual" mesh="right_wrist_roll_link_with_hand" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 147 | &lt;geom name="right_wrist_roll_link_collision" class="collision" type="mesh" mesh="right_wrist_roll_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 148 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 149 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 150 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 151 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 152 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 153 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 154 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 155 | &lt;body name="waist_pitch_link" pos="0.0583 0 -0.0745"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 156 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 157 | &lt;joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 158 | &lt;geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 159 | &lt;body name="waist_roll_link" pos="0.0027 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 160 | &lt;inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 161 | &lt;joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 162 | &lt;geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 163 | &lt;body name="waist_yaw_link" pos="0 0 -0.0832"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 164 | &lt;inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 165 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 166 | &lt;geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 167 | &lt;geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 168 | &lt;body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 169 | &lt;inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 170 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 171 | &lt;geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 172 | &lt;geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 173 | &lt;body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 176 | &lt;geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 177 | &lt;geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 178 | &lt;body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 179 | &lt;inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 180 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 181 | &lt;geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 182 | &lt;geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 183 | &lt;body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 184 | &lt;inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 185 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 186 | &lt;geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 187 | &lt;geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 188 | &lt;body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 189 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 190 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 191 | &lt;geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 192 | &lt;body name="left_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 193 | &lt;inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 194 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 195 | &lt;geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 196 | &lt;geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 197 | &lt;site name="left_ankle_a_anchor" pos="0.0285 0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 198 | &lt;site name="left_ankle_b_anchor" pos="0.0285 -0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 199 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 200 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 201 | &lt;body name="left_ankle_drive_a_body" pos="0.05496 0 -0.16215"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 202 | &lt;inertial pos="0 0.0123638598782 -0.00183982850075" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 203 | &lt;joint name="left_ankle_drive_a_joint" type="hinge" axis="1 0 0" range="-1.30562114071 1.32903657133" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 204 | &lt;geom type="capsule" fromto="0 0 0 0 0.0247277197564 -0.00367965700149" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 205 | &lt;site name="left_ankle_drive_a_tip" pos="0 0.0247277197564 -0.00367965700149" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 206 | &lt;body name="left_ankle_rod_a" pos="0 0.0247277197564 -0.00367965700149"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 207 | &lt;inertial pos="0.001558 -0.0036138598782 -0.0861601714993" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 208 | &lt;joint name="left_ankle_rod_a_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 209 | &lt;geom type="capsule" fromto="0 0 0 0.003116 -0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 210 | &lt;site name="left_ankle_rod_a_end" pos="0.003116 -0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 211 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 212 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 213 | &lt;body name="left_ankle_drive_b_body" pos="0.05496 0 -0.09515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 214 | &lt;inertial pos="0 -0.0123675592057 -0.00181479455926" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 215 | &lt;joint name="left_ankle_drive_b_joint" type="hinge" axis="1 0 0" range="-1.33528922709 1.35677781488" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 216 | &lt;geom type="capsule" fromto="0 0 0 0 -0.0247351184115 -0.00362958911851" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 217 | &lt;site name="left_ankle_drive_b_tip" pos="0 -0.0247351184115 -0.00362958911851" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 218 | &lt;body name="left_ankle_rod_b" pos="0 -0.0247351184115 -0.00362958911851"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 219 | &lt;inertial pos="0.001558 0.00361755920575 -0.119685205441" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 220 | &lt;joint name="left_ankle_rod_b_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 221 | &lt;geom type="capsule" fromto="0 0 0 0.003116 0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 222 | &lt;site name="left_ankle_rod_b_end" pos="0.003116 0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 223 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 224 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 225 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 226 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 227 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 228 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 229 | &lt;body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 230 | &lt;inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 231 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 232 | &lt;geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 233 | &lt;geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 234 | &lt;body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 235 | &lt;inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 236 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 237 | &lt;geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 238 | &lt;geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 239 | &lt;body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 240 | &lt;inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 241 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 242 | &lt;geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 243 | &lt;geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 244 | &lt;body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 245 | &lt;inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 246 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 247 | &lt;geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 248 | &lt;geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 249 | &lt;body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 250 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 251 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.645771823 0.331612558" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 252 | &lt;geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 253 | &lt;body name="right_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 254 | &lt;inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 255 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" damping="0.2" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 256 | &lt;geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 257 | &lt;geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 258 | &lt;site name="right_ankle_a_anchor" pos="0.0285 -0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 259 | &lt;site name="right_ankle_b_anchor" pos="0.0285 0.0175 0.005" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 260 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 261 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 262 | &lt;body name="right_ankle_drive_a_body" pos="0.05496 0 -0.16215"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 263 | &lt;inertial pos="0 -0.0123638598782 -0.00183982850075" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 264 | &lt;joint name="right_ankle_drive_a_joint" type="hinge" axis="1 0 0" range="-1.32903658263 1.30562114074" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 265 | &lt;geom type="capsule" fromto="0 0 0 0 -0.0247277197564 -0.00367965700149" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 266 | &lt;site name="right_ankle_drive_a_tip" pos="0 -0.0247277197564 -0.00367965700149" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 267 | &lt;body name="right_ankle_rod_a" pos="0 -0.0247277197564 -0.00367965700149"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 268 | &lt;inertial pos="0.001558 0.0036138598782 -0.0861601714993" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 269 | &lt;joint name="right_ankle_rod_a_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 270 | &lt;geom type="capsule" fromto="0 0 0 0.003116 0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 271 | &lt;site name="right_ankle_rod_a_end" pos="0.003116 0.00722771975641 -0.172320342999" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 272 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 273 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 274 | &lt;body name="right_ankle_drive_b_body" pos="0.05496 0 -0.09515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 275 | &lt;inertial pos="0 0.0123675592057 -0.00181479455926" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 276 | &lt;joint name="right_ankle_drive_b_joint" type="hinge" axis="1 0 0" range="-1.35677781466 1.33528920965" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 277 | &lt;geom type="capsule" fromto="0 0 0 0 0.0247351184115 -0.00362958911851" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 278 | &lt;site name="right_ankle_drive_b_tip" pos="0 0.0247351184115 -0.00362958911851" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 279 | &lt;body name="right_ankle_rod_b" pos="0 0.0247351184115 -0.00362958911851"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 280 | &lt;inertial pos="0.001558 -0.00361755920575 -0.119685205441" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 281 | &lt;joint name="right_ankle_rod_b_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 282 | &lt;geom type="capsule" fromto="0 0 0 0.003116 -0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 283 | &lt;site name="right_ankle_rod_b_end" pos="0.003116 -0.0072351184115 -0.239370410881" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 284 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 285 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 286 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 287 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 288 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 289 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 290 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 291 | &lt;site name="waist_a_anchor" pos="0.024 -0.0305 -0.001" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 292 | &lt;site name="waist_b_anchor" pos="0.024 0.0305 -0.001" size="0.004" rgba="0.1 0.8 0.1 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 293 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 294 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 295 | &lt;body name="waist_drive_a_body" pos="0.08375 -0.048 -0.0292"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 296 | &lt;inertial pos="0 0.0108606774615 -0.00174518912375" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 297 | &lt;joint name="waist_drive_a_joint" type="hinge" axis="1 0 0" range="-1.12745802302 1.77778248507" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 298 | &lt;geom type="capsule" fromto="0 0 0 0 0.021721354923 -0.00349037824749" size="0.006" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 299 | &lt;site name="waist_drive_a_tip" pos="0 0.021721354923 -0.00349037824749" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 300 | &lt;body name="waist_rod_a" pos="0 0.021721354923 -0.00349037824749"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 301 | &lt;inertial pos="0.000625 -0.00211067746148 -0.0254048108763" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 302 | &lt;joint name="waist_rod_a_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 303 | &lt;geom type="capsule" fromto="0 0 0 0.00125 -0.00422135492297 -0.0508096217525" size="0.004" rgba="0.85 0.35 0.25 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 304 | &lt;site name="waist_rod_a_end" pos="0.00125 -0.00422135492297 -0.0508096217525" size="0.004" rgba="0.85 0.35 0.25 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 305 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 306 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 307 | &lt;body name="waist_drive_b_body" pos="0.08375 0.048 -0.0292"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 308 | &lt;inertial pos="0 -0.0108606774615 -0.00174518912375" mass="0.03" diaginertia="2e-05 2e-05 2e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 309 | &lt;joint name="waist_drive_b_joint" type="hinge" axis="1 0 0" range="-1.77778246273 1.12745786145" actuatorfrcrange="-60 60" armature="0.0137" damping="0.1" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 310 | &lt;geom type="capsule" fromto="0 0 0 0 -0.021721354923 -0.00349037824749" size="0.006" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 311 | &lt;site name="waist_drive_b_tip" pos="0 -0.021721354923 -0.00349037824749" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 312 | &lt;body name="waist_rod_b" pos="0 -0.021721354923 -0.00349037824749"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 313 | &lt;inertial pos="0.000625 0.00211067746148 -0.0254048108763" mass="0.02" diaginertia="1e-05 1e-05 1e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 314 | &lt;joint name="waist_rod_b_ball" type="ball" damping="0.01" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 315 | &lt;geom type="capsule" fromto="0 0 0 0.00125 0.00422135492297 -0.0508096217525" size="0.004" rgba="0.25 0.45 0.85 1" contype="0" conaffinity="0" group="1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 316 | &lt;site name="waist_rod_b_end" pos="0.00125 0.00422135492297 -0.0508096217525" size="0.004" rgba="0.25 0.45 0.85 1" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 317 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 318 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 319 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 320 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 321 | &lt;equality&gt; | Markup element | Defines or closes the equality element. | Parsed by the owning manifest, model or markup loader. | equality |
| 322 | &lt;connect name="waist_a_loop" site1="waist_rod_a_end" site2="waist_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 323 | &lt;connect name="waist_b_loop" site1="waist_rod_b_end" site2="waist_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 324 | &lt;connect name="left_ankle_a_loop" site1="left_ankle_rod_a_end" site2="left_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 325 | &lt;connect name="left_ankle_b_loop" site1="left_ankle_rod_b_end" site2="left_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 326 | &lt;connect name="right_ankle_a_loop" site1="right_ankle_rod_a_end" site2="right_ankle_a_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 327 | &lt;connect name="right_ankle_b_loop" site1="right_ankle_rod_b_end" site2="right_ankle_b_anchor" solref="0.002 1" solimp="0.95 0.99 0.001" /&gt; | Markup element | Defines or closes the connect element. | Parsed by the owning manifest, model or markup loader. | connect |
| 328 | &lt;/equality&gt; | Markup element | Defines or closes the equality element. | Parsed by the owning manifest, model or markup loader. | equality |
| 329 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 330 | &lt;motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 331 | &lt;motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 332 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 333 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 334 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 335 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 336 | &lt;motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 337 | &lt;motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 338 | &lt;motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 339 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 340 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 341 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 342 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 343 | &lt;motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 344 | &lt;motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 345 | &lt;motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 346 | &lt;motor name="waist_drive_a_joint" joint="waist_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 347 | &lt;motor name="waist_drive_b_joint" joint="waist_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 348 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 349 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 350 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 351 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 352 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 353 | &lt;motor name="left_ankle_drive_a_joint" joint="left_ankle_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 354 | &lt;motor name="left_ankle_drive_b_joint" joint="left_ankle_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 355 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 356 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 357 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 358 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 359 | &lt;motor name="right_ankle_drive_a_joint" joint="right_ankle_drive_a_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 360 | &lt;motor name="right_ankle_drive_b_joint" joint="right_ankle_drive_b_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 361 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 362 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 363 | &lt;framepos name="position" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framepos element. | Parsed by the owning manifest, model or markup loader. | framepos |
| 364 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 365 | &lt;velocimeter name="linear-velocity" site="imu" noise="0.001" /&gt; | Markup element | Defines or closes the velocimeter element. | Parsed by the owning manifest, model or markup loader. | velocimeter |
| 366 | &lt;gyro name="angular-velocity" site="imu" noise="0.1" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 367 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 368 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

