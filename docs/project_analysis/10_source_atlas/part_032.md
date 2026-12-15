# Source atlas · Part 32

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_031.md) · [Next part](part_033.md)

<a id="f-559772a65b2c39"></a>

#### 10.224 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_WujiHand/T2_31dof_WujiHand.urdf

- Package and format — · xml · mode depends on caller. 4172 lines.
- Role T2 31dof WujiHand — Robot descriptions, meshes and simulation assets.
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
  490          xyz="0.006433 0.028992 -0.000004"
  491          rpy="0 0 0" />
  492        <mass
  493          value="0.156254" />
  494        <inertia
  495          ixx="0.000120"
  496          ixy="-0.000023"
  497          ixz="0.000000"
  498          iyy="0.000156"
  499          iyz="0.000000"
  500          izz="0.000216" />
  501      </inertial>
  502      <visual>
  503        <origin
  504          xyz="0 0 0"
  505          rpy="0 0 0" />
  506        <geometry>
  507          <mesh
  508            filename="meshes/left_wrist_roll_link.STL" />
  509        </geometry>
  510        <material
  511          name="">
  512          <color
  513            rgba="0.847 0.847 0.847 1" />
  514        </material>
  515      </visual>
  516    </link>
  517    <joint
  518      name="left_wrist_roll_joint"
  519      type="revolute">
  520      <origin
  521        xyz="0 0 0"
  522        rpy="0 0 0" />
  523      <parent
  524        link="left_wrist_yaw_link" />
  525      <child
  526        link="left_wrist_roll_link" />
  527      <axis
  528        xyz="1 0 0" />
  529      <limit
  530        lower="-1.361356817"
  531        upper="0.925024504"
  532        effort="22"
  533        velocity="18.53539666" />
  534    </joint>
  535  
  536  
  537  
  538  
  539  
  540  
  541  
  542  
  543  
  544  
  545  
  546  
  547  
  548  
  549  
  550  
  551  
  552  
  553  
  554  
  555  
  556  
  557  
  558  
  559  
  560  
  561  
  562  
  563  
  564  
  565    <link
  566      name="right_shoulder_pitch_link">
  567      <inertial>
  568        <origin
  569          xyz="0.011491 -0.046750 -0.010016"
  570          rpy="0 0 0" />
  571        <mass
  572          value="0.827" />
  573        <inertia
  574          ixx="0.000548"
  575          ixy="-0.000021"
  576          ixz="-0.000003"
  577          iyy="0.000500"
  578          iyz="0.000024"
  579          izz="0.000548" />
  580      </inertial>
  581      <visual>
  582        <origin
  583          xyz="0 0 0"
  584          rpy="0 0 0" />
  585        <geometry>
  586          <mesh
  587            filename="meshes/right_shoulder_pitch_link.STL" />
  588        </geometry>
  589        <material
  590          name="">
  591          <color
  592            rgba="0.847 0.847 0.847 1" />
  593        </material>
  594      </visual>
  595    </link>
  596    <joint
  597      name="right_shoulder_pitch_joint"
  598      type="revolute">
  599      <origin
  600        xyz="0.0615 -0.11422 0.16458"
  601        rpy="-0.13963 0 0" />
  602      <parent
  603        link="trunk" />
  604      <child
  605        link="right_shoulder_pitch_link" />
  606      <axis
  607        xyz="0 1 0" />
  608      <limit
  609        lower="-3.019419606"
  610        upper="1.710422667"
  611        effort="74"
  612        velocity="23.45722515" />
  613    </joint>
  614    <link
  615      name="right_shoulder_roll_link">
  616      <inertial>
  617        <origin
  618          xyz="0.010335 -0.072674 0.000074"
  619          rpy="0 0 0" />
  620        <mass
  621          value="0.8301" />
  622        <inertia
  623          ixx="0.001117"
  624          ixy="0.000151"
  625          ixz="-0.000002"
  626          iyy="0.000678"
  627          iyz="0.000001"
  628          izz="0.001213" />
  629      </inertial>
  630      <visual>
  631        <origin
  632          xyz="0 0 0"
  633          rpy="0 0 0" />
  634        <geometry>
  635          <mesh
  636            filename="meshes/right_shoulder_roll_link.STL" />
  637        </geometry>
  638        <material
  639          name="">
  640          <color
  641            rgba="0.847 0.847 0.847 1" />
  642        </material>
  643      </visual>
  644    </link>
  645    <joint
  646      name="right_shoulder_roll_joint"
  647      type="revolute">
  648      <origin
  649        xyz="0 -0.04926 -0.0107"
  650        rpy="0.13963 0 0" />
  651      <parent
  652        link="right_shoulder_pitch_link" />
  653      <child
  654        link="right_shoulder_roll_link" />
  655      <axis
  656        xyz="1 0 0" />
  657      <limit
  658        lower="-1.518436449"
  659        upper="1.518436449"
  660        effort="60"
  661        velocity="23.77138441" />
  662    </joint>
  663    <link
  664      name="right_elbow_pitch_link">
  665      <inertial>
  666        <origin
  667          xyz="0.006651 -0.089887 0.003695"
  668          rpy="0 0 0" />
  669        <mass
  670          value="0.95" />
  671        <inertia
  672          ixx="0.001777"
  673          ixy="0.000017"
  674          ixz="-0.000010"
  675          iyy="0.000580"
  676          iyz="-0.000064"
  677          izz="0.001738" />
  678      </inertial>
  679      <visual>
  680        <origin
  681          xyz="0 0 0"
  682          rpy="0 0 0" />
  683        <geometry>
  684          <mesh
  685            filename="meshes/right_elbow_pitch_link.STL" />
  686        </geometry>
  687        <material
  688          name="">
  689          <color
  690            rgba="0.847 0.847 0.847 1" />
  691        </material>
  692      </visual>
  693      <collision>
  694        <origin
  695          xyz="0 0.04 0"
  696          rpy="1.5707963267948966 0 0" />
  697        <geometry>
  698          <cylinder
  699            radius="0.04"
  700            length="0.15" />
  701        </geometry>
  702      </collision>
  703    </link>
  704    <joint
  705      name="right_elbow_pitch_joint"
  706      type="revolute">
  707      <origin
  708        xyz="0.00662 -0.1084 0"
  709        rpy="0 0 0" />
  710      <parent
  711        link="right_shoulder_roll_link" />
  712      <child
  713        link="right_elbow_pitch_link" />
  714      <axis
  715        xyz="0 1 0" />
  716      <limit
  717        lower="-2.059488517"
  718        upper="2.059488517"
  719        effort="60"
  720        velocity="23.77138441" />
  721    </joint>
  722    <link
  723      name="right_elbow_yaw_link">
  724      <inertial>
  725        <origin
  726          xyz="-0.001380 -0.061499 0.004207"
  727          rpy="0 0 0" />
  728        <mass
  729          value="0.51398" />
  730        <inertia
  731          ixx="0.000702"
  732          ixy="-0.000004"
  733          ixz="0.000001"
  734          iyy="0.000364"
  735          iyz="0.000110"
  736          izz="0.000646" />
  737      </inertial>
  738      <visual>
  739        <origin
  740          xyz="0 0 0"
  741          rpy="0 0 0" />
  742        <geometry>
  743          <mesh
  744            filename="meshes/right_elbow_yaw_link.STL" />
  745        </geometry>
  746        <material
  747          name="">
  748          <color
  749            rgba="0.847 0.847 0.847 1" />
  750        </material>
  751      </visual>
  752      <collision>
  753        <origin
  754          xyz="0 0 0"
  755          rpy="0 0 0" />
  756        <geometry>
  757          <cylinder
  758            radius="0.035"
  759            length="0.08" />
  760        </geometry>
  761      </collision>
  762    </link>
  763    <joint
  764      name="right_elbow_yaw_joint"
  765      type="revolute">
  766      <origin
  767        xyz="0.0059 -0.109 0"
  768        rpy="0 0 0" />
  769      <parent
  770        link="right_elbow_pitch_link" />
  771      <child
  772        link="right_elbow_yaw_link" />
  773      <axis
  774        xyz="0 0 1" />
  775      <limit
  776        lower="0.0"
  777        upper="2.103121749"
  778        effort="60"
  779        velocity="23.77138441" />
  780    </joint>
  781    <link
  782      name="right_wrist_pitch_link">
  783      <inertial>
  784        <origin
  785          xyz="-0.000019 -0.047083 0.001560"
  786          rpy="0 0 0" />
  787        <mass
  788          value="0.58371" />
  789        <inertia
  790          ixx="0.000669"
  791          ixy="-0.000000"
  792          ixz="0.000000"
  793          iyy="0.000433"
  794          iyz="0.000007"
  795          izz="0.000593" />
  796      </inertial>
  797      <visual>
  798        <origin
  799          xyz="0 0 0"
  800          rpy="0 0 0" />
  801        <geometry>
  802          <mesh
  803            filename="meshes/right_wrist_pitch_link.STL" />
  804        </geometry>
  805        <material
  806          name="">
  807          <color
  808            rgba="0.847 0.847 0.847 1" />
  809        </material>
  810      </visual>
  811      <collision>
  812        <origin
  813          xyz="0 0 0"
  814          rpy="1.5707963267948966 0 0" />
  815        <geometry>
  816          <cylinder
  817            radius="0.035"
  818            length="0.10" />
  819        </geometry>
  820      </collision>
  821    </link>
  822    <joint
  823      name="right_wrist_pitch_joint"
  824      type="revolute">
  825      <origin
  826        xyz="-0.00092228 -0.094 0"
  827        rpy="0 0 0" />
  828      <parent
  829        link="right_elbow_yaw_link" />
  830      <child
  831        link="right_wrist_pitch_link" />
  832      <axis
  833        xyz="0 1 0" />
  834      <limit
  835        lower="-2.059488517"
  836        upper="2.059488517"
  837        effort="22"
  838        velocity="18.53539666" />
  839    </joint>
  840    <link
  841      name="right_wrist_yaw_link">
  842      <inertial>
  843        <origin
  844          xyz="0.004067 0.001319 0.000413"
  845          rpy="0 0 0" />
  846        <mass
  847          value="0.35861" />
  848        <inertia
  849          ixx="0.000232"
  850          ixy="-0.000001"
  851          ixz="-0.000001"
  852          iyy="0.000237"
  853          iyz="0.000004"
  854          izz="0.000237" />
  855      </inertial>
  856      <visual>
  857        <origin
  858          xyz="0 0 0"
  859          rpy="0 0 0" />
  860        <geometry>
  861          <mesh
  862            filename="meshes/right_wrist_yaw_link.STL" />
  863        </geometry>
  864        <material
  865          name="">
  866          <color
  867            rgba="0.847 0.847 0.847 1" />
  868        </material>
  869      </visual>
  870    </link>
  871    <joint
  872      name="right_wrist_yaw_joint"
  873      type="revolute">
  874      <origin
  875        xyz="0 -0.118 0"
  876        rpy="0 0 0" />
  877      <parent
  878        link="right_wrist_pitch_link" />
  879      <child
  880        link="right_wrist_yaw_link" />
  881      <axis
  882        xyz="0 0 1" />
  883      <limit
  884        lower="-0.678933079"
  885        upper="0.748746249"
  886        effort="22"
  887        velocity="18.53539666" />
  888    </joint>
  889    <link
  890      name="right_wrist_roll_link">
  891      <inertial>
  892        <origin
  893          xyz="0.006433  -0.028992  -0.000004"
  894          rpy="0 0 0" />
  895        <mass
  896          value="0.156254" />
  897        <inertia
  898          ixx="0.000120"
  899          ixy="0.000023"
  900          ixz="0.000000"
  901          iyy="0.000156"
  902          iyz="0.000000"
  903          izz="0.000216" />
  904      </inertial>
  905      <visual>
  906        <origin
  907          xyz="0 0 0"
  908          rpy="0 0 0" />
  909        <geometry>
  910          <mesh
  911            filename="meshes/right_wrist_roll_link.STL" />
  912        </geometry>
  913        <material
  914          name="">
  915          <color
  916            rgba="0.847 0.847 0.847 1" />
  917        </material>
  918      </visual>
  919    </link>
  920    <joint
  921      name="right_wrist_roll_joint"
  922      type="revolute">
  923      <origin
  924        xyz="0 0 0"
  925        rpy="0 0 0" />
  926      <parent
  927        link="right_wrist_yaw_link" />
  928      <child
  929        link="right_wrist_roll_link" />
  930      <axis
  931        xyz="1 0 0" />
  932      <limit
  933        lower="-0.925024504"
  934        upper="1.361356817"
  935        effort="22"
  936        velocity="18.53539666" />
  937    </joint>
  938  
  939  
  940  
  941  
  942  
  943  
  944  
  945  
  946  
  947  
  948  
  949  
  950  
  951  
  952  
  953  
  954    <link
  955      name="waist_pitch_link">
  956      <inertial>
  957        <origin
  958          xyz="-0.000276 0.000000 -0.003164"
  959          rpy="0 0 0" />
  960        <mass
  961          value="0.1325" />
  962        <inertia
  963          ixx="0.000019"
  964          ixy="0.000000"
  965          ixz="0.000000"
  966          iyy="0.000018"
  967          iyz="0.000000"
  968          izz="0.000027" />
  969      </inertial>
  970      <visual>
  971        <origin
  972          xyz="0 0 0"
  973          rpy="0 0 0" />
  974        <geometry>
  975          <mesh
  976            filename="meshes/waist_pitch_link.STL" />
  977        </geometry>
  978        <material
  979          name="">
  980          <color
  981            rgba="0.2078 0.2078 0.2078 1" />
  982        </material>
  983      </visual>
  984    </link>
  985    <joint
  986      name="waist_pitch_joint"
  987      type="revolute">
  988      <origin
  989        xyz="0.0583 0 -0.0745"
  990        rpy="0 0 0" />
  991      <parent
  992        link="trunk" />
  993      <child
  994        link="waist_pitch_link" />
  995      <axis
  996        xyz="0 1 0" />
  997      <limit
  998        lower="-0.750491578"
  999        upper="0.558505361"
 1000        effort="138"
 1001        velocity="11.88569221" />
 1002    </joint>
 1003    <link
 1004      name="waist_roll_link">
 1005      <inertial>
 1006        <origin
 1007          xyz="0.000390 0.000105 -0.060020"
 1008          rpy="0 0 0" />
 1009        <mass
 1010          value="1.62248" />
 1011        <inertia
 1012          ixx="0.001816"
 1013          ixy="0.000000"
 1014          ixz="0.000011"
 1015          iyy="0.001829"
 1016          iyz="0.000001"
 1017          izz="0.000987" />
 1018      </inertial>
 1019      <visual>
 1020        <origin
 1021          xyz="0 0 0"
 1022          rpy="0 0 0" />
 1023        <geometry>
 1024          <mesh
 1025            filename="meshes/waist_roll_link.STL" />
 1026        </geometry>
 1027        <material
 1028          name="">
 1029          <color
 1030            rgba="0.2078 0.2078 0.2078 1" />
 1031        </material>
 1032      </visual>
 1033    </link>
 1034    <joint
 1035      name="waist_roll_joint"
 1036      type="revolute">
 1037      <origin
 1038        xyz="0.0027 0 -0.008"
 1039        rpy="0 0 0" />
 1040      <parent
 1041        link="waist_pitch_link" />
 1042      <child
 1043        link="waist_roll_link" />
 1044      <axis
 1045        xyz="1 0 0" />
 1046      <limit
 1047        lower="-0.357792497"
 1048        upper="0.357792497"
 1049        effort="144"
 1050        velocity="9.50855376" />
 1051    </joint>
 1052    <link
 1053      name="waist_yaw_link">
 1054      <inertial>
 1055        <origin
 1056          xyz="0.000386 0.000002 -0.079302"
 1057          rpy="0 0 0" />
 1058        <mass
 1059          value="3.44095" />
 1060        <inertia
 1061          ixx="0.009967"
 1062          ixy="-0.000005"
 1063          ixz="0.000021"
 1064          iyy="0.004833"
 1065          iyz="0.000000"
 1066          izz="0.009439" />
 1067      </inertial>
 1068      <visual>
 1069        <origin
 1070          xyz="0 0 0"
 1071          rpy="0 0 0" />
 1072        <geometry>
 1073          <mesh
 1074            filename="meshes/waist_yaw_link.STL" />
 1075        </geometry>
 1076        <material
 1077          name="">
 1078          <color
 1079            rgba="0.847 0.847 0.847 1" />
 1080        </material>
 1081      </visual>
 1082      <collision>
 1083        <origin
 1084          xyz="0 0 0"
 1085          rpy="0 0 0" />
 1086        <geometry>
 1087          <mesh
 1088            filename="meshes/waist_yaw_link_collision.STL" />
 1089        </geometry>
 1090      </collision>
 1091    </link>
 1092    <joint
 1093      name="waist_yaw_joint"
 1094      type="revolute">
 1095      <origin
 1096        xyz="0 0 -0.0832"
 1097        rpy="0 0 0" />
 1098      <parent
 1099        link="waist_roll_link" />
 1100      <child
 1101        link="waist_yaw_link" />
 1102      <axis
 1103        xyz="0 0 1" />
 1104      <limit
 1105        lower="-2.408554368"
 1106        upper="2.408554368"
 1107        effort="135"
 1108        velocity="20.94395102" />
 1109    </joint>
 1110    <link
 1111      name="left_hip_pitch_link">
 1112      <inertial>
 1113        <origin
 1114          xyz="-0.012810 0.039172 -0.056087"
 1115          rpy="0 0 0" />
 1116        <mass
 1117          value="1.4465" />
 1118        <inertia
 1119          ixx="0.001481"
 1120          ixy="-0.000023"
 1121          ixz="0.000051"
 1122          iyy="0.001345"
 1123          iyz="-0.000084"
 1124          izz="0.001207" />
 1125      </inertial>
 1126      <visual>
 1127        <origin
 1128          xyz="0 0 0"
 1129          rpy="0 0 0" />
 1130        <geometry>
 1131          <mesh
 1132            filename="meshes/left_hip_pitch_link.STL" />
 1133        </geometry>
 1134        <material
 1135          name="">
 1136          <color
 1137            rgba="0.847 0.847 0.847 1" />
 1138        </material>
 1139      </visual>
 1140      <collision>
 1141        <origin
 1142          xyz="-0.006 0.040414 -0.058925"
 1143          rpy="0 1.5707963267948966 0" />
 1144        <geometry>
 1145          <cylinder
 1146            radius="0.04"
 1147            length="0.11" />
 1148        </geometry>
 1149      </collision>
 1150    </link>
 1151    <joint
 1152      name="left_hip_pitch_joint"
 1153      type="revolute">
 1154      <origin
 1155        xyz="0 0.076211 -0.090904"
 1156        rpy="-0.2618 0 0" />
 1157      <parent
 1158        link="waist_yaw_link" />
 1159      <child
 1160        link="left_hip_pitch_link" />
 1161      <axis
 1162        xyz="0 1 0" />
 1163      <limit
 1164        lower="-2.932153143"
 1165        upper="2.234021443"
 1166        effort="135"
 1167        velocity="20.94395102" />
 1168    </joint>
 1169    <link
 1170      name="left_hip_roll_link">
 1171      <inertial>
 1172        <origin
 1173          xyz="0.021535 0.000342 -0.029932"
 1174          rpy="0 0 0" />
 1175        <mass
 1176          value="0.409" />
 1177        <inertia
 1178          ixx="0.000630"
 1179          ixy="-0.000002"
 1180          ixz="0.000115"
 1181          iyy="0.000596"
 1182          iyz="-0.000002"
 1183          izz="0.000418" />
 1184      </inertial>
 1185      <visual>
 1186        <origin
 1187          xyz="0 0 0"
 1188          rpy="0 0 0" />
 1189        <geometry>
 1190          <mesh
 1191            filename="meshes/left_hip_roll_link.STL" />
 1192        </geometry>
 1193        <material
 1194          name="">
 1195          <color
 1196            rgba="0.847 0.847 0.847 1" />
 1197        </material>
 1198      </visual>
 1199      <collision>
 1200        <origin
 1201          xyz="0.005 0.0 -0.12"
 1202          rpy="0 0 0" />
 1203        <geometry>
 1204          <cylinder
 1205            radius="0.05"
 1206            length="0.12" />
 1207        </geometry>
 1208      </collision>
 1209    </link>
 1210    <joint
 1211      name="left_hip_roll_joint"
 1212      type="revolute">
 1213      <origin
 1214        xyz="0 0.040414 -0.058925"
 1215        rpy="0.2618 0 0" />
 1216      <parent
 1217        link="left_hip_pitch_link" />
 1218      <child
 1219        link="left_hip_roll_link" />
 1220      <axis
 1221        xyz="1 0 0" />
 1222      <limit
 1223        lower="-0.575958653"
 1224        upper="1.535889742"
 1225        effort="135"
 1226        velocity="20.94395102" />
 1227    </joint>
 1228    <link
 1229      name="left_hip_yaw_link">
 1230      <inertial>
 1231        <origin
 1232          xyz="-0.012074 -0.0088744 -0.120867"
 1233          rpy="0 0 0" />
 1234        <mass
 1235          value="3.0381" />
 1236        <inertia
 1237          ixx="0.022958"
 1238          ixy="0.000442"
 1239          ixz="0.003217"
 1240          iyy="0.023323"
 1241          iyz="0.002324"
 1242          izz="0.003711" />
 1243      </inertial>
 1244      <visual>
 1245        <origin
 1246          xyz="0 0 0"
 1247          rpy="0 0 0" />
 1248        <geometry>
 1249          <mesh
 1250            filename="meshes/left_hip_yaw_link.STL" />
 1251        </geometry>
 1252        <material
 1253          name="">
 1254          <color
 1255            rgba="0.847 0.847 0.847 1" />
 1256        </material>
 1257      </visual>
 1258      <collision>
 1259        <origin
 1260          xyz="-0.025 -0.013 -0.205"
 1261          rpy="1.5707963267948966 0 0" />
 1262        <geometry>
 1263          <cylinder
 1264            radius="0.05"
 1265            length="0.11" />
 1266        </geometry>
 1267      </collision>
 1268    </link>
 1269    <joint
 1270      name="left_hip_yaw_joint"
 1271      type="revolute">
 1272      <origin
 1273        xyz="0.0052077 0 -0.069095"
 1274        rpy="0 0 0" />
 1275      <parent
 1276        link="left_hip_roll_link" />
 1277      <child
 1278        link="left_hip_yaw_link" />
 1279      <axis
 1280        xyz="0 0 1" />
 1281      <limit
 1282        lower="-2.757620218"
 1283        upper="2.757620218"
 1284        effort="135"
 1285        velocity="20.94395102" />
 1286    </joint>
 1287    <link
 1288      name="left_knee_pitch_link">
 1289      <inertial>
 1290        <origin
 1291          xyz="0.026976 0.001486 -0.136575"
 1292          rpy="0 0 0" />
 1293        <mass
 1294          value="2.7266" />
 1295        <inertia
 1296          ixx="0.016508"
 1297          ixy="-0.000114"
 1298          ixz="-0.001286"
 1299          iyy="0.016697"
 1300          iyz="0.000509"
 1301          izz="0.002297" />
 1302      </inertial>
 1303      <visual>
 1304        <origin
 1305          xyz="0 0 0"
 1306          rpy="0 0 0" />
 1307        <geometry>
 1308          <mesh
 1309            filename="meshes/left_knee_pitch_link.STL" />
 1310        </geometry>
 1311        <material
 1312          name="">
 1313          <color
 1314            rgba="0.847 0.847 0.847 1" />
 1315        </material>
 1316      </visual>
 1317      <collision>
 1318        <origin
 1319          xyz="0.026 0.0 -0.17"
 1320          rpy="0 0 0" />
 1321        <geometry>
 1322          <box
 1323            size="0.105 0.09 0.17" />
 1324        </geometry>
 1325      </collision>
 1326    </link>
 1327    <joint
 1328      name="left_knee_pitch_joint"
 1329      type="revolute">
 1330      <origin
 1331        xyz="-0.0283 0 -0.20868"
 1332        rpy="0 0 0" />
 1333      <parent
 1334        link="left_hip_yaw_link" />
 1335      <child
 1336        link="left_knee_pitch_link" />
 1337      <axis
 1338        xyz="0 1 0" />
 1339      <limit
 1340        lower="0.0"
 1341        upper="2.583087293"
 1342        effort="135"
 1343        velocity="20.94395102" />
 1344    </joint>
 1345    <link
 1346      name="left_ankle_pitch_link">
 1347      <inertial>
 1348        <origin
 1349          xyz="-0.000276 0.000000 -0.003164"
 1350          rpy="0 0 0" />
 1351        <mass
 1352          value="0.1274" />
 1353        <inertia
 1354          ixx="0.000019"
 1355          ixy="0.000000"
 1356          ixz="0.000000"
 1357          iyy="0.000018"
 1358          iyz="0.000000"
 1359          izz="0.000027" />
 1360      </inertial>
 1361      <visual>
 1362        <origin
 1363          xyz="0 0 0"
 1364          rpy="0 0 0" />
 1365        <geometry>
 1366          <mesh
 1367            filename="meshes/left_ankle_pitch_link.STL" />
 1368        </geometry>
 1369        <material
 1370          name="">
 1371          <color
 1372            rgba="0.847 0.847 0.847 1" />
 1373        </material>
 1374      </visual>
 1375    </link>
 1376    <joint
 1377      name="left_ankle_pitch_joint"
 1378      type="revolute">
 1379      <origin
 1380        xyz="0.029576 0 -0.33515"
 1381        rpy="0 0 0" />
 1382      <parent
 1383        link="left_knee_pitch_link" />
 1384      <child
 1385        link="left_ankle_pitch_link" />
 1386      <axis
 1387        xyz="0 1 0" />
 1388      <limit
 1389        lower="-0.837758041"
 1390        upper="0.575958653"
 1391        effort="132"
 1392        velocity="16.63996909" />
 1393    </joint>
 1394    <link
 1395      name="left_ankle_roll_link">
 1396      <inertial>
 1397        <origin
 1398          xyz="0.028351 -0.000058 -0.012984"
 1399          rpy="0 0 0" />
 1400        <mass
 1401          value="0.5237" />
 1402        <inertia
 1403          ixx="0.000274"
 1404          ixy="0.000002"
 1405          ixz="-0.000088"
 1406          iyy="0.001677"
 1407          iyz="0.000000"
 1408          izz="0.001766" />
 1409      </inertial>
 1410      <visual>
 1411        <origin
 1412          xyz="0 0 0"
 1413          rpy="0 0 0" />
 1414        <geometry>
 1415          <mesh
 1416            filename="meshes/left_ankle_roll_link.STL" />
 1417        </geometry>
 1418        <material
 1419          name="">
 1420          <color
 1421            rgba="0.2078 0.2078 0.2078 1" />
 1422        </material>
 1423      </visual>
 1424      <collision>
 1425        <origin
 1426          xyz="0 0 0"
 1427          rpy="0 0 0" />
 1428        <geometry>
 1429          <mesh
 1430            filename="meshes/left_ankle_roll_link.STL" />
 1431        </geometry>
 1432      </collision>
 1433    </link>
 1434    <joint
 1435      name="left_ankle_roll_joint"
 1436      type="revolute">
 1437      <origin
 1438        xyz="0 0 -0.008"
 1439        rpy="0 0 0" />
 1440      <parent
 1441        link="left_ankle_pitch_link" />
 1442      <child
 1443        link="left_ankle_roll_link" />
 1444      <axis
 1445        xyz="1 0 0" />
 1446      <limit
 1447        lower="-0.314159265"
 1448        upper="0.314159265"
 1449        effort="72"
 1450        velocity="23.77138441" />
 1451    </joint>
 1452    <link
 1453      name="right_hip_pitch_link">
 1454      <inertial>
 1455        <origin
 1456          xyz="-0.012810 -0.039172 -0.056087"
 1457          rpy="0 0 0" />
 1458        <mass
 1459          value="1.4465" />
 1460        <inertia
 1461          ixx="0.001481"
 1462          ixy="0.000023"
 1463          ixz="0.000051"
 1464          iyy="0.001345"
 1465          iyz="0.000084"
 1466          izz="0.001207" />
 1467      </inertial>
 1468      <visual>
 1469        <origin
 1470          xyz="0 0 0"
 1471          rpy="0 0 0" />
 1472        <geometry>
 1473          <mesh
 1474            filename="meshes/right_hip_pitch_link.STL" />
 1475        </geometry>
 1476        <material
 1477          name="">
 1478          <color
 1479            rgba="0.847 0.847 0.847 1" />
 1480        </material>
 1481      </visual>
 1482      <collision>
 1483        <origin
 1484          xyz="-0.006 -0.040414 -0.058925"
 1485          rpy="0 1.5707963267948966 0" />
 1486        <geometry>
 1487          <cylinder
 1488            radius="0.04"
 1489            length="0.11" />
 1490        </geometry>
 1491      </collision>
 1492    </link>
 1493    <joint
 1494      name="right_hip_pitch_joint"
 1495      type="revolute">
 1496      <origin
 1497        xyz="0 -0.076211 -0.090904"
 1498        rpy="0.2618 0 0" />
 1499      <parent
 1500        link="waist_yaw_link" />
 1501      <child
 1502        link="right_hip_pitch_link" />
 1503      <axis
 1504        xyz="0 1 0" />
 1505      <limit
 1506        lower="-2.932153143"
 1507        upper="2.234021443"
 1508        effort="135"
 1509        velocity="20.94395102" />
 1510    </joint>
 1511    <link
 1512      name="right_hip_roll_link">
 1513      <inertial>
 1514        <origin
 1515          xyz="0.021535 -0.000342 -0.029932"
 1516          rpy="0 0 0" />
 1517        <mass
 1518          value="0.409" />
 1519        <inertia
 1520          ixx="0.000630"
 1521          ixy="0.000002"
 1522          ixz="0.000115"
 1523          iyy="0.000596"
 1524          iyz="0.000002"
 1525          izz="0.000418" />
 1526      </inertial>
 1527      <visual>
 1528        <origin
 1529          xyz="0 0 0"
 1530          rpy="0 0 0" />
 1531        <geometry>
 1532          <mesh
 1533            filename="meshes/right_hip_roll_link.STL" />
 1534        </geometry>
 1535        <material
 1536          name="">
 1537          <color
 1538            rgba="0.847 0.847 0.847 1" />
 1539        </material>
 1540      </visual>
 1541      <collision>
 1542        <origin
 1543          xyz="0.005 0.0 -0.12"
 1544          rpy="0 0 0" />
 1545        <geometry>
 1546          <cylinder
 1547            radius="0.05"
 1548            length="0.12" />
 1549        </geometry>
 1550      </collision>
 1551    </link>
 1552    <joint
 1553      name="right_hip_roll_joint"
 1554      type="revolute">
 1555      <origin
 1556        xyz="0 -0.040414 -0.058925"
 1557        rpy="-0.2618 0 0" />
 1558      <parent
 1559        link="right_hip_pitch_link" />
 1560      <child
 1561        link="right_hip_roll_link" />
 1562      <axis
 1563        xyz="1 0 0" />
 1564      <limit
 1565        lower="-1.535889742"
 1566        upper="0.575958653"
 1567        effort="135"
 1568        velocity="20.94395102" />
 1569    </joint>
 1570    <link
 1571      name="right_hip_yaw_link">
 1572      <inertial>
 1573        <origin
 1574          xyz="-0.012074 0.0088744 -0.120867"
 1575          rpy="0 0 0" />
 1576        <mass
 1577          value="3.0381" />
 1578        <inertia
 1579          ixx="0.022958"
 1580          ixy="-0.000442"
 1581          ixz="0.003217"
 1582          iyy="0.023323"
 1583          iyz="-0.002324"
 1584          izz="0.003711" />
 1585      </inertial>
 1586      <visual>
 1587        <origin
 1588          xyz="0 0 0"
 1589          rpy="0 0 0" />
 1590        <geometry>
 1591          <mesh
 1592            filename="meshes/right_hip_yaw_link.STL" />
 1593        </geometry>
 1594        <material
 1595          name="">
 1596          <color
 1597            rgba="0.847 0.847 0.847 1" />
 1598        </material>
 1599      </visual>
 1600      <collision>
 1601        <origin
 1602          xyz="-0.025 0.013 -0.205"
 1603          rpy="1.5707963267948966 0 0" />
 1604        <geometry>
 1605          <cylinder
 1606            radius="0.05"
 1607            length="0.11" />
 1608        </geometry>
 1609      </collision>
 1610    </link>
 1611    <joint
 1612      name="right_hip_yaw_joint"
 1613      type="revolute">
 1614      <origin
 1615        xyz="0.0052077 0 -0.069095"
 1616        rpy="0 0 0" />
 1617      <parent
 1618        link="right_hip_roll_link" />
 1619      <child
 1620        link="right_hip_yaw_link" />
 1621      <axis
 1622        xyz="0 0 1" />
 1623      <limit
 1624        lower="-2.757620218"
 1625        upper="2.757620218"
 1626        effort="135"
 1627        velocity="20.94395102" />
 1628    </joint>
 1629    <link
 1630      name="right_knee_pitch_link">
 1631      <inertial>
 1632        <origin
 1633          xyz="0.026976 -0.001486 -0.136575"
 1634          rpy="0 0 0" />
 1635        <mass
 1636          value="2.7266" />
 1637        <inertia
 1638          ixx="0.016508"
 1639          ixy="0.000114"
 1640          ixz="-0.001286"
 1641          iyy="0.016697"
 1642          iyz="-0.000509"
 1643          izz="0.002297" />
 1644      </inertial>
 1645      <visual>
 1646        <origin
 1647          xyz="0 0 0"
 1648          rpy="0 0 0" />
 1649        <geometry>
 1650          <mesh
 1651            filename="meshes/right_knee_pitch_link.STL" />
 1652        </geometry>
 1653        <material
 1654          name="">
 1655          <color
 1656            rgba="0.847 0.847 0.847 1" />
 1657        </material>
 1658      </visual>
 1659      <collision>
 1660        <origin
 1661          xyz="0.026 0.0 -0.17"
 1662          rpy="0 0 0" />
 1663        <geometry>
 1664          <box
 1665            size="0.105 0.09 0.17" />
 1666        </geometry>
 1667      </collision>
 1668    </link>
 1669    <joint
 1670      name="right_knee_pitch_joint"
 1671      type="revolute">
 1672      <origin
 1673        xyz="-0.0283 0 -0.20868"
 1674        rpy="0 0 0" />
 1675      <parent
 1676        link="right_hip_yaw_link" />
 1677      <child
 1678        link="right_knee_pitch_link" />
 1679      <axis
 1680        xyz="0 1 0" />
 1681      <limit
 1682        lower="0.0"
 1683        upper="2.583087293"
 1684        effort="135"
 1685        velocity="20.94395102" />
 1686    </joint>
 1687    <link
 1688      name="right_ankle_pitch_link">
 1689      <inertial>
 1690        <origin
 1691          xyz="-0.000276 0.000000 -0.003164"
 1692          rpy="0 0 0" />
 1693        <mass
 1694          value="0.1274" />
 1695        <inertia
 1696          ixx="0.000019"
 1697          ixy="0.000000"
 1698          ixz="0.000000"
 1699          iyy="0.000018"
 1700          iyz="0.000000"
 1701          izz="0.000027" />
 1702      </inertial>
 1703      <visual>
 1704        <origin
 1705          xyz="0 0 0"
 1706          rpy="0 0 0" />
 1707        <geometry>
 1708          <mesh
 1709            filename="meshes/right_ankle_pitch_link.STL" />
 1710        </geometry>
 1711        <material
 1712          name="">
 1713          <color
 1714            rgba="0.847 0.847 0.847 1" />
 1715        </material>
 1716      </visual>
 1717    </link>
 1718    <joint
 1719      name="right_ankle_pitch_joint"
 1720      type="revolute">
 1721      <origin
 1722        xyz="0.029576 0 -0.33515"
 1723        rpy="0 0 0" />
 1724      <parent
 1725        link="right_knee_pitch_link" />
 1726      <child
 1727        link="right_ankle_pitch_link" />
 1728      <axis
 1729        xyz="0 1 0" />
 1730      <limit
 1731        lower="-0.837758041"
 1732        upper="0.575958653"
 1733        effort="132"
 1734        velocity="16.63996909" />
 1735    </joint>
 1736    <link
 1737      name="right_ankle_roll_link">
 1738      <inertial>
 1739        <origin
 1740          xyz="0.028351 0.000058 -0.012984"
 1741          rpy="0 0 0" />
 1742        <mass
 1743          value="0.5237" />
 1744        <inertia
 1745          ixx="0.000274"
 1746          ixy="0.000002"
 1747          ixz="-0.000088"
 1748          iyy="0.001677"
 1749          iyz="0.000000"
 1750          izz="0.001766" />
 1751      </inertial>
 1752      <visual>
 1753        <origin
 1754          xyz="0 0 0"
 1755          rpy="0 0 0" />
 1756        <geometry>
 1757          <mesh
 1758            filename="meshes/right_ankle_roll_link.STL" />
 1759        </geometry>
 1760        <material
 1761          name="">
 1762          <color
 1763            rgba="0.2078 0.2078 0.2078 1" />
 1764        </material>
 1765      </visual>
 1766      <collision>
 1767        <origin
 1768          xyz="0 0 0"
 1769          rpy="0 0 0" />
 1770        <geometry>
 1771          <mesh
 1772            filename="meshes/right_ankle_roll_link.STL" />
 1773        </geometry>
 1774      </collision>
 1775    </link>
 1776    <joint
 1777      name="right_ankle_roll_joint"
 1778      type="revolute">
 1779      <origin
 1780        xyz="0 0 -0.008"
 1781        rpy="0 0 0" />
 1782      <parent
 1783        link="right_ankle_pitch_link" />
 1784      <child
 1785        link="right_ankle_roll_link" />
 1786      <axis
 1787        xyz="1 0 0" />
 1788      <limit
 1789        lower="-0.314159265"
 1790        upper="0.314159265"
 1791        effort="72"
 1792        velocity="23.77138441" />
 1793    </joint>
 1794    <link
 1795      name="logo">
 1796      <inertial>
 1797        <origin
 1798          xyz="0 0 0"
 1799          rpy="0 0 0" />
 1800        <mass
 1801          value="0.001" />
 1802        <inertia
 1803          ixx="0.000001"
 1804          ixy="0.00000"
 1805          ixz="0.00000"
 1806          iyy="0.000001"
 1807          iyz="0.00000"
 1808          izz="0.000001" />
 1809      </inertial>
 1810      <visual>
 1811        <origin
 1812          xyz="0 0 0"
 1813          rpy="0 0 0" />
 1814        <geometry>
 1815          <mesh
 1816            filename="meshes/logo.STL" />
 1817        </geometry>
 1818        <material
 1819          name="">
 1820          <color
 1821            rgba="0.2078 0.2078 0.2078 1" />
 1822        </material>
 1823      </visual>
 1824    </link>
 1825    <joint
 1826      name="logo"
 1827      type="fixed">
 1828      <origin
 1829        xyz="0 0 0"
 1830        rpy="0 0 0" />
 1831      <parent
 1832        link="trunk" />
 1833      <child
 1834        link="logo" />
 1835      <axis
 1836        xyz="0 0 0" />
 1837    </joint>
 1838  
 1839  
 1840  
 1841  
 1842  
 1843  
 1844  
 1845  
 1846  
 1847  
 1848  
 1849  
 1850  <link
 1851      name="left_palm_link">
 1852      <inertial><origin xyz="-0.0029787944008666 -0.000452551657325986 0.036654705440297" rpy="0 0 0"/><mass value="0.16914"/><inertia ixx="0.00014" ixy="2.54e-06" ixz="6.91e-06" iyy="9.47e-05" iyz="-6.63e-06" izz="6e-05"/></inertial>
 1853      <visual>
 1854        <origin
 1855          xyz="0 0 0"
 1856          rpy="0 0 0" />
 1857        <geometry>
 1858          <mesh
 1859            filename="meshes/left_palm_link.STL" />
 1860        </geometry>
 1861        <material
 1862          name="">
 1863          <color
 1864            rgba="0.2078 0.2078 0.2078 1" />
 1865        </material>
 1866      </visual>
 1867      <collision>
 1868        <origin
 1869          xyz="0 0 0"
 1870          rpy="0 0 0" />
 1871        <geometry>
 1872          <mesh
 1873            filename="meshes/left_palm_link.STL" />
 1874        </geometry>
 1875      </collision>
 1876    </link>
 1877  <joint
 1878      name="left_palm_joint"
 1879      type="fixed">
 1880      <origin
 1881        xyz="0 0.0735 0"
 1882        rpy="-1.5708 1.5708 0" />
 1883      <parent
 1884        link="left_wrist_roll_link" />
 1885      <child
 1886        link="left_palm_link" />
 1887      <axis
 1888        xyz="0 0 0" />
 1889    </joint>
 1890  
 1891  
 1892    <link
 1893      name="left_finger1_link1">
 1894      <inertial><origin xyz="-0.00312584337053766 0.00124334711478157 -0.00755622685821667" rpy="0 0 0"/><mass value="0.0075"/><inertia ixx="3.2e-07" ixy="-2e-08" ixz="0.0" iyy="3e-07" iyz="4e-08" izz="2.3e-07"/></inertial>
 1895      <visual>
 1896        <origin
 1897          xyz="0 0 0"
 1898          rpy="0 0 0" />
 1899        <geometry>
 1900          <mesh
 1901            filename="meshes/left_finger1_link1.STL" />
 1902        </geometry>
 1903        <material
 1904          name="">
 1905          <color
 1906            rgba="0.2078 0.2078 0.2078 1" />
 1907        </material>
 1908      </visual>
 1909      <collision>
 1910        <origin
 1911          xyz="0 0 0"
 1912          rpy="0 0 0" />
 1913        <geometry>
 1914          <mesh
 1915            filename="meshes/left_finger1_link1.STL" />
 1916        </geometry>
 1917      </collision>
 1918    </link>
 1919    <joint
 1920      name="left_finger1_joint1"
 1921      type="revolute">
 1922      <origin
 1923        xyz="0.00843985365597852 -0.0205866432293554 0.0288928344107784"
 1924        rpy="1.5023139401368 0.43577167910554 3.11264835810693" />
 1925      <parent
 1926        link="left_palm_link" />
 1927      <child
 1928        link="left_finger1_link1" />
 1929      <axis
 1930        xyz="0 1 0" />
 1931      <limit
 1932        lower="0.0475"
 1933        upper="1.6033"
 1934        effort="0.4452"
 1935        velocity="8.587" />
 1936    </joint>
 1937    <link
 1938      name="left_finger1_link2">
 1939      <inertial><origin xyz="-0.00142783471547994 1.46615421709184e-05 -0.0156342507741224" rpy="0 0 0"/><mass value="0.0248"/><inertia ixx="2.76e-06" ixy="2e-08" ixz="1e-08" iyy="2.81e-06" iyz="2e-08" izz="6.8e-07"/></inertial>
 1940      <visual>
 1941        <origin
 1942          xyz="0 0 0"
 1943          rpy="0 0 0" />
 1944        <geometry>
 1945          <mesh
 1946            filename="meshes/left_finger1_link2.STL" />
 1947        </geometry>
 1948        <material
 1949          name="">
 1950          <color
 1951            rgba="0.2078 0.2078 0.2078 1" />
 1952        </material>
 1953      </visual>
 1954      <collision>
 1955        <origin
 1956          xyz="0 0 0"
 1957          rpy="0 0 0" />
 1958        <geometry>
 1959          <mesh
 1960            filename="meshes/left_finger1_link2.STL" />
 1961        </geometry>
 1962      </collision>
 1963    </link>
 1964    <joint
 1965      name="left_finger1_joint2"
 1966      type="revolute">
 1967      <origin
 1968        xyz="-0.0054483 0.0058191 -0.01388"
 1969        rpy="0.14937 -0.34623 1.5901" />
 1970      <parent
 1971        link="left_finger1_link1" />
 1972      <child
 1973        link="left_finger1_link2" />
 1974      <axis
 1975        xyz="0 -1 0" />
 1976      <limit
 1977        lower="-0.1387"
 1978        upper="0.9324"
 1979        effort="0.4259"
 1980        velocity="11.1" />
 1981    </joint>
 1982    <link
 1983      name="left_finger1_link3">
 1984      <inertial><origin xyz="0.00112319665690949 1.57299540108416e-05 -0.0130565799894585" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.46e-06" ixy="0.0" ixz="-2e-08" iyy="1.42e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 1985      <visual>
 1986        <origin
 1987          xyz="0 0 0"
 1988          rpy="0 0 0" />
 1989        <geometry>
 1990          <mesh
 1991            filename="meshes/left_finger1_link3.STL" />
 1992        </geometry>
 1993        <material
 1994          name="">
 1995          <color
 1996            rgba="0.2078 0.2078 0.2078 1" />
 1997        </material>
 1998      </visual>
 1999      <collision>
 2000        <origin
 2001          xyz="0 0 0"
 2002          rpy="0 0 0" />
 2003        <geometry>
 2004          <mesh
 2005            filename="meshes/left_finger1_link3.STL" />
 2006        </geometry>
 2007      </collision>
 2008    </link>
 2009    <joint
 2010      name="left_finger1_joint3"
 2011      type="revolute">
 2012      <origin
 2013        xyz="-0.000846961087777298 0.000991504133990267 -0.0346562987377679"
 2014        rpy="0.0332538563601251 0.0117623260174173 -1.90877003040037" />
 2015      <parent
 2016        link="left_finger1_link2" />
 2017      <child
 2018        link="left_finger1_link3" />
 2019      <axis
 2020        xyz="0 1 0" />
 2021      <limit
 2022        lower="-0.4642"
 2023        upper="1.5623"
 2024        effort="0.1888"
 2025        velocity="13.578" />
 2026    </joint>
 2027    <link
 2028      name="left_finger1_link4">
 2029      <inertial><origin xyz="0.00119215114836296 1.41428709807684e-05 -0.00821130287749315" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.18e-06" ixy="0.0" ixz="1.2e-07" iyy="1.25e-06" iyz="0.0" izz="5.1e-07"/></inertial>
 2030      <visual>
 2031        <origin
 2032          xyz="0 0 0"
 2033          rpy="0 0 0" />
 2034        <geometry>
 2035          <mesh
 2036            filename="meshes/left_finger1_link4.STL" />
 2037        </geometry>
 2038        <material
 2039          name="">
 2040          <color
 2041            rgba="0.2078 0.2078 0.2078 1" />
 2042        </material>
 2043      </visual>
 2044      <collision>
 2045        <origin
 2046          xyz="0 0 0"
 2047          rpy="0 0 0" />
 2048        <geometry>
 2049          <mesh
 2050            filename="meshes/left_finger1_link4.STL" />
 2051        </geometry>
 2052      </collision>
 2053    </link>
 2054    <joint
 2055      name="left_finger1_joint4"
 2056      type="revolute">
 2057      <origin
 2058        xyz="0 0 -0.0294999998969489"
 2059        rpy="0 0 0" />
 2060      <parent
 2061        link="left_finger1_link3" />
 2062      <child
 2063        link="left_finger1_link4" />
 2064      <axis
 2065        xyz="0 1 0" />
 2066      <limit
 2067        lower="-0.4699"
 2068        upper="1.5568"
 2069        effort="0.1468"
 2070        velocity="12.863" />
 2071    </joint>
 2072    <link
 2073      name="left_finger1_tip_link">
 2074      <inertial><origin xyz="-0.000321120906836544 5.07425935932157e-05 0.000622110779642859" rpy="0 0 0"/><mass value="0.0041"/><inertia ixx="5.5e-07" ixy="0.0" ixz="2e-08" iyy="5.2e-07" iyz="0.0" izz="2.7e-07"/></inertial>
 2075      <visual>
 2076        <origin
 2077          xyz="0 0 0"
 2078          rpy="0 0 0" />
 2079        <geometry>
 2080          <mesh
 2081            filename="meshes/left_finger1_tip_link.STL" />
 2082        </geometry>
 2083        <material
 2084          name="">
 2085          <color
 2086            rgba="0.2078 0.2078 0.2078 1" />
 2087        </material>
 2088      </visual>
 2089      <collision>
 2090        <origin
 2091          xyz="0 0 0"
 2092          rpy="0 0 0" />
 2093        <geometry>
 2094          <mesh
 2095            filename="meshes/left_finger1_tip_link.STL" />
 2096        </geometry>
 2097      </collision>
 2098    </link>
 2099    <joint
 2100      name="left_finger1_tip_fixed"
 2101      type="fixed">
 2102      <origin
 2103        xyz="0.00104999999999626 0 -0.0235000000000007"
 2104        rpy="3.14159265358971 0 -3.14159265358979" />
 2105      <parent
 2106        link="left_finger1_link4" />
 2107      <child
 2108        link="left_finger1_tip_link" />
 2109      <axis
 2110        xyz="0 0 0" />
 2111    </joint>
 2112    <link
 2113      name="left_finger2_link1">
 2114      <inertial><origin xyz="-0.00134243892861889 -5.65576364214282e-09 0.000258175161295587" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 2115      <visual>
 2116        <origin
 2117          xyz="0 0 0"
 2118          rpy="0 0 0" />
 2119        <geometry>
 2120          <mesh
 2121            filename="meshes/left_finger2_link1.STL" />
 2122        </geometry>
 2123        <material
 2124          name="">
 2125          <color
 2126            rgba="0.2078 0.2078 0.2078 1" />
 2127        </material>
 2128      </visual>
 2129      <collision>
 2130        <origin
 2131          xyz="0 0 0"
 2132          rpy="0 0 0" />
 2133        <geometry>
 2134          <mesh
 2135            filename="meshes/left_finger2_link1.STL" />
 2136        </geometry>
 2137      </collision>
 2138    </link>
 2139    <joint
 2140      name="left_finger2_joint1"
 2141      type="revolute">
 2142      <origin
 2143        xyz="-0.00587008921400943 -0.0294338632807759 0.0919165306703557"
 2144        rpy="0.110463316505378 -0.0251937198594477 0.223332069867641" />
 2145      <parent
 2146        link="left_palm_link" />
 2147      <child
 2148        link="left_finger2_link1" />
 2149      <axis
 2150        xyz="0 1 0" />
 2151      <limit
 2152        lower="-0.1585"
 2153        upper="1.5604"
 2154        effort="0.6188"
 2155        velocity="8.203" />
 2156    </joint>
 2157    <link
 2158      name="left_finger2_link2">
 2159      <inertial><origin xyz="-0.00453252206258244 4.38298002711224e-07 0.0209110403187525" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 2160      <visual>
 2161        <origin
 2162          xyz="0 0 0"
 2163          rpy="0 0 0" />
 2164        <geometry>
 2165          <mesh
 2166            filename="meshes/left_finger2_link2.STL" />
 2167        </geometry>
 2168        <material
 2169          name="">
 2170          <color
 2171            rgba="0.2078 0.2078 0.2078 1" />
 2172        </material>
 2173      </visual>
 2174      <collision>
 2175        <origin
 2176          xyz="0 0 0"
 2177          rpy="0 0 0" />
 2178        <geometry>
 2179          <mesh
 2180            filename="meshes/left_finger2_link2.STL" />
 2181        </geometry>
 2182      </collision>
 2183    </link>
 2184    <joint
 2185      name="left_finger2_joint2"
 2186      type="revolute">
 2187      <origin
 2188        xyz="0.000389540189408399 0 0.00402230398376657"
 2189        rpy="0 -0.0462278050739338 0" />
 2190      <parent
 2191        link="left_finger2_link1" />
 2192      <child
 2193        link="left_finger2_link2" />
 2194      <axis
 2195        xyz="-1 0 0" />
 2196      <limit
 2197        lower="-0.37"
 2198        upper="0.37"
 2199        effort="0.1822"
 2200        velocity="8.115" />
 2201    </joint>
 2202    <link
 2203      name="left_finger2_link3">
 2204      <inertial><origin xyz="-0.00112187305056449 -6.72383091306211e-05 0.0157188385130449" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 2205      <visual>
 2206        <origin
 2207          xyz="0 0 0"
 2208          rpy="0 0 0" />
 2209        <geometry>
 2210          <mesh
 2211            filename="meshes/left_finger2_link3.STL" />
 2212        </geometry>
 2213        <material
 2214          name="">
 2215          <color
 2216            rgba="0.2078 0.2078 0.2078 1" />
 2217        </material>
 2218      </visual>
 2219      <collision>
 2220        <origin
 2221          xyz="0 0 0"
 2222          rpy="0 0 0" />
 2223        <geometry>
 2224          <mesh
 2225            filename="meshes/left_finger2_link3.STL" />
 2226        </geometry>
 2227      </collision>
 2228    </link>
 2229    <joint
 2230      name="left_finger2_joint3"
 2231      type="revolute">
 2232      <origin
 2233        xyz="-0.00312502624735005 0.000100282455430194 0.0436176874512652"
 2234        rpy="0 0 0.000268612717770449" />
 2235      <parent
 2236        link="left_finger2_link2" />
 2237      <child
 2238        link="left_finger2_link3" />
 2239      <axis
 2240        xyz="0 1 0" />
 2241      <limit
 2242        lower="-0.4777"
 2243        upper="1.5485"
 2244        effort="0.2251"
 2245        velocity="13.578" />
 2246    </joint>
 2247    <link
 2248      name="left_finger2_link4">
 2249      <inertial><origin xyz="-0.000894378084124292 -8.29346633020867e-05 0.00535175866484416" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 2250      <visual>
 2251        <origin
 2252          xyz="0 0 0"
 2253          rpy="0 0 0" />
 2254        <geometry>
 2255          <mesh
 2256            filename="meshes/left_finger2_link4.STL" />
 2257        </geometry>
 2258        <material
 2259          name="">
 2260          <color
 2261            rgba="0.2078 0.2078 0.2078 1" />
 2262        </material>
 2263      </visual>
 2264      <collision>
 2265        <origin
 2266          xyz="0 0 0"
 2267          rpy="0 0 0" />
 2268        <geometry>
 2269          <mesh
 2270            filename="meshes/left_finger2_link4.STL" />
 2271        </geometry>
 2272      </collision>
 2273    </link>
 2274    <joint
 2275      name="left_finger2_joint4"
 2276      type="revolute">
 2277      <origin
 2278        xyz="0 0 0.0294999999999921"
 2279        rpy="0 0 0" />
 2280      <parent
 2281        link="left_finger2_link3" />
 2282      <child
 2283        link="left_finger2_link4" />
 2284      <axis
 2285        xyz="0 1 0" />
 2286      <limit
 2287        lower="-0.4683"
 2288        upper="1.5753"
 2289        effort="0.2170"
 2290        velocity="12.863" />
 2291    </joint>
 2292    <link
 2293      name="left_finger2_tip_link">
 2294      <inertial><origin xyz="0.000717599084723131 -8.44809051070428e-06 -0.00585768176210114" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 2295      <visual>
 2296        <origin
 2297          xyz="0 0 0"
 2298          rpy="0 0 0" />
 2299        <geometry>
 2300          <mesh
 2301            filename="meshes/left_finger2_tip_link.STL" />
 2302        </geometry>
 2303        <material
 2304          name="">
 2305          <color
 2306            rgba="0.2078 0.2078 0.2078 1" />
 2307        </material>
 2308      </visual>
 2309      <collision>
 2310        <origin
 2311          xyz="0 0 0"
 2312          rpy="0 0 0" />
 2313        <geometry>
 2314          <mesh
 2315            filename="meshes/left_finger2_tip_link.STL" />
 2316        </geometry>
 2317      </collision>
 2318    </link>
 2319    <joint
 2320      name="left_finger2_tip_fixed"
 2321      type="fixed">
 2322      <origin
 2323        xyz="-0.00199999998882132 -9.99999775618474E-05 0.0239466139626726"
 2324        rpy="0 0 0" />
 2325      <parent
 2326        link="left_finger2_link4" />
 2327      <child
 2328        link="left_finger2_tip_link" />
 2329      <axis
 2330        xyz="0 0 0" />
 2331    </joint>
 2332    <link
 2333      name="left_finger3_link1">
 2334      <inertial><origin xyz="-0.00135189648465354 -1.49581419299494e-08 0.000202846484209235" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 2335      <visual>
 2336        <origin
 2337          xyz="0 0 0"
 2338          rpy="0 0 0" />
 2339        <geometry>
 2340          <mesh
 2341            filename="meshes/left_finger3_link1.STL" />
 2342        </geometry>
 2343        <material
 2344          name="">
 2345          <color
 2346            rgba="0.2078 0.2078 0.2078 1" />
 2347        </material>
 2348      </visual>
 2349      <collision>
 2350        <origin
 2351          xyz="0 0 0"
 2352          rpy="0 0 0" />
 2353        <geometry>
 2354          <mesh
 2355            filename="meshes/left_finger3_link1.STL" />
 2356        </geometry>
 2357      </collision>
 2358    </link>
 2359    <joint
 2360      name="left_finger3_joint1"
 2361      type="revolute">
 2362      <origin
 2363        xyz="-0.01046 -0.0074615 0.089544"
 2364        rpy="5.0693E-05 0 -0.00057944" />
 2365      <parent
 2366        link="left_palm_link" />
 2367      <child
 2368        link="left_finger3_link1" />
 2369      <axis
 2370        xyz="0 1 0" />
 2371      <limit
 2372        lower="-0.1644"
 2373        upper="1.5516"
 2374        effort="0.6494"
 2375        velocity="8.203" />
 2376    </joint>
 2377    <link
 2378      name="left_finger3_link2">
 2379      <inertial><origin xyz="-0.00633780329162388 3.07421349281852e-06 0.0204364275125137" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 2380      <visual>
 2381        <origin
 2382          xyz="0 0 0"
 2383          rpy="0 0 0" />
 2384        <geometry>
 2385          <mesh
 2386            filename="meshes/left_finger3_link2.STL" />
 2387        </geometry>
 2388        <material
 2389          name="">
 2390          <color
 2391            rgba="0.2078 0.2078 0.2078 1" />
 2392        </material>
 2393      </visual>
 2394      <collision>
 2395        <origin
 2396          xyz="0 0 0"
 2397          rpy="0 0 0" />
 2398        <geometry>
 2399          <mesh
 2400            filename="meshes/left_finger3_link2.STL" />
 2401        </geometry>
 2402      </collision>
 2403    </link>
 2404    <joint
 2405      name="left_finger3_joint2"
 2406      type="revolute">
 2407      <origin
 2408        xyz="0.000224188923157675 0 0.00403489896760838"
 2409        rpy="0 -0.0872664630099629 0" />
 2410      <parent
 2411        link="left_finger3_link1" />
 2412      <child
 2413        link="left_finger3_link2" />
 2414      <axis
 2415        xyz="-1 0 0" />
 2416      <limit
 2417        lower="-0.37"
 2418        upper="0.37"
 2419        effort="0.1827"
 2420        velocity="8.115" />
 2421    </joint>
 2422    <link
 2423      name="left_finger3_link3">
 2424      <inertial><origin xyz="-0.00112187206031908 -6.72195699478878e-05 0.0157188383883545" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 2425      <visual>
 2426        <origin
 2427          xyz="0 0 0"
 2428          rpy="0 0 0" />
 2429        <geometry>
 2430          <mesh
 2431            filename="meshes/left_finger3_link3.STL" />
 2432        </geometry>
 2433        <material
 2434          name="">
 2435          <color
 2436            rgba="0.2078 0.2078 0.2078 1" />
 2437        </material>
 2438      </visual>
 2439      <collision>
 2440        <origin
 2441          xyz="0 0 0"
 2442          rpy="0 0 0" />
 2443        <geometry>
 2444          <mesh
 2445            filename="meshes/left_finger3_link3.STL" />
 2446        </geometry>
 2447      </collision>
 2448    </link>
 2449    <joint
 2450      name="left_finger3_joint3"
 2451      type="revolute">
 2452      <origin
 2453        xyz="-0.00312502618421547 0.000100282625113788 0.0436176874508615"
 2454        rpy="0 0 0.000268612717747223" />
 2455      <parent
 2456        link="left_finger3_link2" />
 2457      <child
 2458        link="left_finger3_link3" />
 2459      <axis
 2460        xyz="0 1 0" />
 2461      <limit
 2462        lower="-0.4739"
 2463        upper="1.5512"
 2464        effort="0.2078"
 2465        velocity="13.578" />
 2466    </joint>
 2467    <link
 2468      name="left_finger3_link4">
 2469      <inertial><origin xyz="-0.000894360550804676 -8.29500264891304e-05 0.00535176646607979" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 2470      <visual>
 2471        <origin
 2472          xyz="0 0 0"
 2473          rpy="0 0 0" />
 2474        <geometry>
 2475          <mesh
 2476            filename="meshes/left_finger3_link4.STL" />
 2477        </geometry>
 2478        <material
 2479          name="">
 2480          <color
 2481            rgba="0.2078 0.2078 0.2078 1" />
 2482        </material>
 2483      </visual>
 2484      <collision>
 2485        <origin
 2486          xyz="0 0 0"
 2487          rpy="0 0 0" />
 2488        <geometry>
 2489          <mesh
 2490            filename="meshes/left_finger3_link4.STL" />
 2491        </geometry>
 2492      </collision>
 2493    </link>
 2494    <joint
 2495      name="left_finger3_joint4"
 2496      type="revolute">
 2497      <origin
 2498        xyz="0 0 0.0294999999999998"
 2499        rpy="0 0 0" />
 2500      <parent
 2501        link="left_finger3_link3" />
 2502      <child
 2503        link="left_finger3_link4" />
 2504      <axis
 2505        xyz="0 1 0" />
 2506      <limit
 2507        lower="-0.4684"
 2508        upper="1.5745"
 2509        effort="0.2018"
 2510        velocity="12.863" />
 2511    </joint>
 2512    <link
 2513      name="left_finger3_tip_link">
 2514      <inertial><origin xyz="0.000762258859382664 -7.6173785743764e-07 -0.00585762976136608" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 2515      <visual>
 2516        <origin
 2517          xyz="0 0 0"
 2518          rpy="0 0 0" />
 2519        <geometry>
 2520          <mesh
 2521            filename="meshes/left_finger3_tip_link.STL" />
 2522        </geometry>
 2523        <material
 2524          name="">
 2525          <color
 2526            rgba="0.2078 0.2078 0.2078 1" />
 2527        </material>
 2528      </visual>
 2529      <collision>
 2530        <origin
 2531          xyz="0 0 0"
 2532          rpy="0 0 0" />
 2533        <geometry>
 2534          <mesh
 2535            filename="meshes/left_finger3_tip_link.STL" />
 2536        </geometry>
 2537      </collision>
 2538    </link>
 2539    <joint
 2540      name="left_finger3_tip_fixed"
 2541      type="fixed">
 2542      <origin
 2543        xyz="-0.00199999998882053 -9.99999999926624E-05 0.0239466139625789"
 2544        rpy="0 0 0" />
 2545      <parent
 2546        link="left_finger3_link4" />
 2547      <child
 2548        link="left_finger3_tip_link" />
 2549      <axis
 2550        xyz="0 0 0" />
 2551    </joint>
 2552    <link
 2553      name="left_finger4_link1">
 2554      <inertial><origin xyz="-0.00135118675339803 -9.65326286614387e-09 0.000207528544014832" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 2555      <visual>
 2556        <origin
 2557          xyz="0 0 0"
 2558          rpy="0 0 0" />
 2559        <geometry>
 2560          <mesh
 2561            filename="meshes/left_finger4_link1.STL" />
 2562        </geometry>
 2563        <material
 2564          name="">
 2565          <color
 2566            rgba="0.2078 0.2078 0.2078 1" />
 2567        </material>
 2568      </visual>
 2569      <collision>
 2570        <origin
 2571          xyz="0 0 0"
 2572          rpy="0 0 0" />
 2573        <geometry>
 2574          <mesh
 2575            filename="meshes/left_finger4_link1.STL" />
 2576        </geometry>
 2577      </collision>
 2578    </link>
 2579    <joint
 2580      name="left_finger4_joint1"
 2581      type="revolute">
 2582      <origin
 2583        xyz="-0.0076649 0.013712 0.084429"
 2584        rpy="-0.090059 0 -0.054679" />
 2585      <parent
 2586        link="left_palm_link" />
 2587      <child
 2588        link="left_finger4_link1" />
 2589      <axis
 2590        xyz="0 1 0" />
 2591      <limit
 2592        lower="-0.1554"
 2593        upper="1.5585"
 2594        effort="0.6389"
 2595        velocity="8.203" />
 2596    </joint>
 2597    <link
 2598      name="left_finger4_link2">
 2599      <inertial><origin xyz="-0.00452747286008461 0.0002141653801618 0.0209110368688094" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 2600      <visual>
 2601        <origin
 2602          xyz="0 0 0"
 2603          rpy="0 0 0" />
 2604        <geometry>
 2605          <mesh
 2606            filename="meshes/left_finger4_link2.STL" />
 2607        </geometry>
 2608        <material
 2609          name="">
 2610          <color
 2611            rgba="0.2078 0.2078 0.2078 1" />
 2612        </material>
 2613      </visual>
 2614      <collision>
 2615        <origin
 2616          xyz="0 0 0"
 2617          rpy="0 0 0" />
 2618        <geometry>
 2619          <mesh
 2620            filename="meshes/left_finger4_link2.STL" />
 2621        </geometry>
 2622      </collision>
 2623    </link>
 2624    <joint
 2625      name="left_finger4_joint2"
 2626      type="revolute">
 2627      <origin
 2628        xyz="0.000238272023819444 0 0.00403409169489746"
 2629        rpy="0 -0.0837758044893524 0" />
 2630      <parent
 2631        link="left_finger4_link1" />
 2632      <child
 2633        link="left_finger4_link2" />
 2634      <axis
 2635        xyz="-1 0 0" />
 2636      <limit
 2637        lower="-0.37"
 2638        upper="0.37"
 2639        effort="0.1832"
 2640        velocity="8.115" />
 2641    </joint>
 2642    <link
 2643      name="left_finger4_link3">
 2644      <inertial><origin xyz="-0.00112187686014802 -6.72060755895765e-05 0.015718842473584" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 2645      <visual>
 2646        <origin
 2647          xyz="0 0 0"
 2648          rpy="0 0 0" />
 2649        <geometry>
 2650          <mesh
 2651            filename="meshes/left_finger4_link3.STL" />
 2652        </geometry>
 2653        <material
 2654          name="">
 2655          <color
 2656            rgba="0.2078 0.2078 0.2078 1" />
 2657        </material>
 2658      </visual>
 2659      <collision>
 2660        <origin
 2661          xyz="0 0 0"
 2662          rpy="0 0 0" />
 2663        <geometry>
 2664          <mesh
 2665            filename="meshes/left_finger4_link3.STL" />
 2666        </geometry>
 2667      </collision>
 2668    </link>
 2669    <joint
 2670      name="left_finger4_joint3"
 2671      type="revolute">
 2672      <origin
 2673        xyz="-0.00312502629370909 0.000100282441161618 0.0436176874512648"
 2674        rpy="0 0 0.000268623287696204" />
 2675      <parent
 2676        link="left_finger4_link2" />
 2677      <child
 2678        link="left_finger4_link3" />
 2679      <axis
 2680        xyz="0 1 0" />
 2681      <limit
 2682        lower="-0.4765"
 2683        upper="1.5487"
 2684        effort="0.2249"
 2685        velocity="13.578" />
 2686    </joint>
 2687    <link
 2688      name="left_finger4_link4">
 2689      <inertial><origin xyz="-0.000894364002322151 -8.29585181423027e-05 0.00535176963985756" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 2690      <visual>
 2691        <origin
 2692          xyz="0 0 0"
 2693          rpy="0 0 0" />
 2694        <geometry>
 2695          <mesh
 2696            filename="meshes/left_finger4_link4.STL" />
 2697        </geometry>
 2698        <material
 2699          name="">
 2700          <color
 2701            rgba="0.2078 0.2078 0.2078 1" />
 2702        </material>
 2703      </visual>
 2704      <collision>
 2705        <origin
 2706          xyz="0 0 0"
 2707          rpy="0 0 0" />
 2708        <geometry>
 2709          <mesh
 2710            filename="meshes/left_finger4_link4.STL" />
 2711        </geometry>
 2712      </collision>
 2713    </link>
 2714    <joint
 2715      name="left_finger4_joint4"
 2716      type="revolute">
 2717      <origin
 2718        xyz="0 0 0.0295000000000005"
 2719        rpy="0 0 0" />
 2720      <parent
 2721        link="left_finger4_link3" />
 2722      <child
 2723        link="left_finger4_link4" />
 2724      <axis
 2725        xyz="0 1 0" />
 2726      <limit
 2727        lower="-0.4777"
 2728        upper="1.5634"
 2729        effort="0.2044"
 2730        velocity="12.863" />
 2731    </joint>
 2732    <link
 2733      name="left_finger4_tip_link">
 2734      <inertial><origin xyz="0.00076005480047972 -1.77864189068594e-05 -0.00585759702543506" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 2735      <visual>
 2736        <origin
 2737          xyz="0 0 0"
 2738          rpy="0 0 0" />
 2739        <geometry>
 2740          <mesh
 2741            filename="meshes/left_finger4_tip_link.STL" />
 2742        </geometry>
 2743        <material
 2744          name="">
 2745          <color
 2746            rgba="0.2078 0.2078 0.2078 1" />
 2747        </material>
 2748      </visual>
 2749      <collision>
 2750        <origin
 2751          xyz="0 0 0"
 2752          rpy="0 0 0" />
 2753        <geometry>
 2754          <mesh
 2755            filename="meshes/left_finger4_tip_link.STL" />
 2756        </geometry>
 2757      </collision>
 2758    </link>
 2759    <joint
 2760      name="left_finger4_tip_fixed"
 2761      type="fixed">
 2762      <origin
 2763        xyz="-0.00199999999999928 -9.99999794204474E-05 0.0239466139617312"
 2764        rpy="0 0 0" />
 2765      <parent
 2766        link="left_finger4_link4" />
 2767      <child
 2768        link="left_finger4_tip_link" />
 2769      <axis
 2770        xyz="0 0 0" />
 2771    </joint>
 2772    <link
 2773      name="left_finger5_link1">
 2774      <inertial><origin xyz="-0.00135329447496806 -2.35789230987327e-08 0.000193346570700414" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 2775      <visual>
 2776        <origin
 2777          xyz="0 0 0"
 2778          rpy="0 0 0" />
 2779        <geometry>
 2780          <mesh
 2781            filename="meshes/left_finger5_link1.STL" />
 2782        </geometry>
 2783        <material
 2784          name="">
 2785          <color
 2786            rgba="0.2078 0.2078 0.2078 1" />
 2787        </material>
 2788      </visual>
 2789      <collision>
 2790        <origin
 2791          xyz="0 0 0"
 2792          rpy="0 0 0" />
 2793        <geometry>
 2794          <mesh
 2795            filename="meshes/left_finger5_link1.STL" />
 2796        </geometry>
 2797      </collision>
 2798    </link>
 2799    <joint
 2800      name="left_finger5_joint1"
 2801      type="revolute">
 2802      <origin
 2803        xyz="-0.00226865105948153 0.0340011106647822 0.0742813381432918"
 2804        rpy="-0.191650218499317 0 -0.175676455157885" />
 2805      <parent
 2806        link="left_palm_link" />
 2807      <child
 2808        link="left_finger5_link1" />
 2809      <axis
 2810        xyz="0 1 0" />
 2811      <limit
 2812        lower="-0.1626"
 2813        upper="1.5585"
 2814        effort="0.6441"
 2815        velocity="8.203" />
 2816    </joint>
 2817    <link
 2818      name="left_finger5_link2">
 2819      <inertial><origin xyz="-0.00453252784898839 4.36745136160599e-07 0.0209110443867004" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 2820      <visual>
 2821        <origin
 2822          xyz="0 0 0"
 2823          rpy="0 0 0" />
 2824        <geometry>
 2825          <mesh
 2826            filename="meshes/left_finger5_link2.STL" />
 2827        </geometry>
 2828        <material
 2829          name="">
 2830          <color
 2831            rgba="0.2078 0.2078 0.2078 1" />
 2832        </material>
 2833      </visual>
 2834      <collision>
 2835        <origin
 2836          xyz="0 0 0"
 2837          rpy="0 0 0" />
 2838        <geometry>
 2839          <mesh
 2840            filename="meshes/left_finger5_link2.STL" />
 2841        </geometry>
 2842      </collision>
 2843    </link>
 2844    <joint
 2845      name="left_finger5_joint2"
 2846      type="revolute">
 2847      <origin
 2848        xyz="0.000196015009673409 0 0.00403636545307588"
 2849        rpy="0 -0.0942477800158131 0" />
 2850      <parent
 2851        link="left_finger5_link1" />
 2852      <child
 2853        link="left_finger5_link2" />
 2854      <axis
 2855        xyz="-1 0 0" />
 2856      <limit
 2857        lower="-0.37"
 2858        upper="0.37"
 2859        effort="0.1798"
 2860        velocity="8.115" />
 2861    </joint>
 2862    <link
 2863      name="left_finger5_link3">
 2864      <inertial><origin xyz="-0.00112187608632448 -6.71933271821773e-05 0.0157188470383108" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 2865      <visual>
 2866        <origin
 2867          xyz="0 0 0"
 2868          rpy="0 0 0" />
 2869        <geometry>
 2870          <mesh
 2871            filename="meshes/left_finger5_link3.STL" />
 2872        </geometry>
 2873        <material
 2874          name="">
 2875          <color
 2876            rgba="0.2078 0.2078 0.2078 1" />
 2877        </material>
 2878      </visual>
 2879      <collision>
 2880        <origin
 2881          xyz="0 0 0"
 2882          rpy="0 0 0" />
 2883        <geometry>
 2884          <mesh
 2885            filename="meshes/left_finger5_link3.STL" />
 2886        </geometry>
 2887      </collision>
 2888    </link>
 2889    <joint
 2890      name="left_finger5_joint3"
 2891      type="revolute">
 2892      <origin
 2893        xyz="-0.00312502637316564 0.000100282626826854 0.0436176864544762"
 2894        rpy="0 0 0.000268612717748753" />
 2895      <parent
 2896        link="left_finger5_link2" />
 2897      <child
 2898        link="left_finger5_link3" />
 2899      <axis
 2900        xyz="0 1 0" />
 2901      <limit
 2902        lower="-0.4768"
 2903        upper="1.5490"
 2904        effort="0.2384"
 2905        velocity="13.578" />
 2906    </joint>
 2907    <link
 2908      name="left_finger5_link4">
 2909      <inertial><origin xyz="-0.000894376068463737 -8.29587184504807e-05 0.00535176561210726" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 2910      <visual>
 2911        <origin
 2912          xyz="0 0 0"
 2913          rpy="0 0 0" />
 2914        <geometry>
 2915          <mesh
 2916            filename="meshes/left_finger5_link4.STL" />
 2917        </geometry>
 2918        <material
 2919          name="">
 2920          <color
 2921            rgba="0.2078 0.2078 0.2078 1" />
 2922        </material>
 2923      </visual>
 2924      <collision>
 2925        <origin
 2926          xyz="0 0 0"
 2927          rpy="0 0 0" />
 2928        <geometry>
 2929          <mesh
 2930            filename="meshes/left_finger5_link4.STL" />
 2931        </geometry>
 2932      </collision>
 2933    </link>
 2934    <joint
 2935      name="left_finger5_joint4"
 2936      type="revolute">
 2937      <origin
 2938        xyz="0 0 0.0295000009963936"
 2939        rpy="0 0 0" />
 2940      <parent
 2941        link="left_finger5_link3" />
 2942      <child
 2943        link="left_finger5_link4" />
 2944      <axis
 2945        xyz="0 1 0" />
 2946      <limit
 2947        lower="-0.4683"
 2948        upper="1.5735"
 2949        effort="0.1866"
 2950        velocity="12.863" />
 2951    </joint>
 2952    <link
 2953      name="left_finger5_tip_link">
 2954      <inertial><origin xyz="0.000743020095030855 4.15556515511589e-06 -0.00585759127452531" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 2955      <visual>
 2956        <origin
 2957          xyz="0 0 0"
 2958          rpy="0 0 0" />
 2959        <geometry>
 2960          <mesh
 2961            filename="meshes/left_finger5_tip_link.STL" />
 2962        </geometry>
 2963        <material
 2964          name="">
 2965          <color
 2966            rgba="0.2078 0.2078 0.2078 1" />
 2967        </material>
 2968      </visual>
 2969      <collision>
 2970        <origin
 2971          xyz="0 0 0"
 2972          rpy="0 0 0" />
 2973        <geometry>
 2974          <mesh
 2975            filename="meshes/left_finger5_tip_link.STL" />
 2976        </geometry>
 2977      </collision>
 2978    </link>
 2979    <joint
 2980      name="left_finger5_tip_fixed"
 2981      type="fixed">
 2982      <origin
 2983        xyz="-0.00200000001120192 -9.99999794204162E-05 0.0239466139607956"
 2984        rpy="0 0 0" />
 2985      <parent
 2986        link="left_finger5_link4" />
 2987      <child
 2988        link="left_finger5_tip_link" />
 2989      <axis
 2990        xyz="0 0 0" />
 2991    </joint>
 2992  
 2993  
 2994  
 2995  
 2996  
 2997  
 2998  
 2999  
 3000  
 3001  <link
 3002      name="right_palm_link">
 3003      <inertial><origin xyz="-0.0029795 0.00045572 0.036654" rpy="0 0 0"/><mass value="0.16914"/><inertia ixx="0.00014" ixy="2.54e-06" ixz="6.91e-06" iyy="9.47e-05" iyz="-6.63e-06" izz="6e-05"/></inertial>
 3004      <visual>
 3005        <origin
 3006          xyz="0 0 0"
 3007          rpy="0 0 0" />
 3008        <geometry>
 3009          <mesh
 3010            filename="meshes/right_palm_link.STL" />
 3011        </geometry>
 3012        <material
 3013          name="">
 3014          <color
 3015            rgba="0.2078 0.2078 0.2078 1" />
 3016        </material>
 3017      </visual>
 3018      <collision>
 3019        <origin
 3020          xyz="0 0 0"
 3021          rpy="0 0 0" />
 3022        <geometry>
 3023          <mesh
 3024            filename="meshes/right_palm_link.STL" />
 3025        </geometry>
 3026      </collision>
 3027    </link>
 3028  <joint
 3029      name="right_palm_joint"
 3030      type="fixed">
 3031      <origin
 3032        xyz="0 -0.0735 0"
 3033        rpy="1.5708 1.5708 0" />
 3034      <parent
 3035        link="right_wrist_roll_link" />
 3036      <child
 3037        link="right_palm_link" />
 3038      <axis
 3039        xyz="0 0 0" />
 3040    </joint>
 3041  
 3042  
 3043    <link
 3044      name="right_finger1_link1">
 3045      <inertial><origin xyz="-0.0024628 -0.0014428 0.0077802" rpy="0 0 0"/><mass value="0.0075"/><inertia ixx="3.2e-07" ixy="-2e-08" ixz="0.0" iyy="3e-07" iyz="4e-08" izz="2.3e-07"/></inertial>
 3046      <visual>
 3047        <origin
 3048          xyz="0 0 0"
 3049          rpy="0 0 0" />
 3050        <geometry>
 3051          <mesh
 3052            filename="meshes/right_finger1_link1.STL" />
 3053        </geometry>
 3054        <material
 3055          name="">
 3056          <color
 3057            rgba="0.2078 0.2078 0.2078 1" />
 3058        </material>
 3059      </visual>
 3060      <collision>
 3061        <origin
 3062          xyz="0 0 0"
 3063          rpy="0 0 0" />
 3064        <geometry>
 3065          <mesh
 3066            filename="meshes/right_finger1_link1.STL" />
 3067        </geometry>
 3068      </collision>
 3069    </link>
 3070    <joint
 3071      name="right_finger1_joint1"
 3072      type="revolute">
 3073      <origin
 3074        xyz="0.0085244 0.020575 0.028712"
 3075        rpy="-1.328 -0.37161 -0.7307" />
 3076      <parent
 3077        link="right_palm_link" />
 3078      <child
 3079        link="right_finger1_link1" />
 3080      <axis
 3081        xyz="-0 1 -0" />
 3082      <limit
 3083        lower="0.0475"
 3084        upper="1.6033"
 3085        effort="0.4452"
 3086        velocity="8.58701992" />
 3087    </joint>
 3088    <link
 3089      name="right_finger1_link2">
 3090      <inertial><origin xyz="0.0011196 -1.2405e-05 0.015663" rpy="0 0 0"/><mass value="0.0248"/><inertia ixx="2.76e-06" ixy="2e-08" ixz="1e-08" iyy="2.81e-06" iyz="2e-08" izz="6.8e-07"/></inertial>
 3091      <visual>
 3092        <origin
 3093          xyz="0 0 0"
 3094          rpy="0 0 0" />
 3095        <geometry>
 3096          <mesh
 3097            filename="meshes/right_finger1_link2.STL" />
 3098        </geometry>
 3099        <material
 3100          name="">
 3101          <color
 3102            rgba="0.2078 0.2078 0.2078 1" />
 3103        </material>
 3104      </visual>
 3105      <collision>
 3106        <origin
 3107          xyz="0 0 0"
 3108          rpy="0 0 0" />
 3109        <geometry>
 3110          <mesh
 3111            filename="meshes/right_finger1_link2.STL" />
 3112        </geometry>
 3113      </collision>
 3114    </link>
 3115    <joint
 3116      name="right_finger1_joint2"
 3117      type="revolute">
 3118      <origin
 3119        xyz="-0.0047549 -0.0060191 0.014132"
 3120        rpy="-0.57428 -0.23677 1.8034" />
 3121      <parent
 3122        link="right_finger1_link1" />
 3123      <child
 3124        link="right_finger1_link2" />
 3125      <axis
 3126        xyz="-0 -1 -0" />
 3127      <limit
 3128        lower="-0.1387"
 3129        upper="0.9324"
 3130        effort="0.4259"
 3131        velocity="11.10029404" />
 3132    </joint>
 3133    <link
 3134      name="right_finger1_link3">
 3135      <inertial><origin xyz="-0.0011235 -1.579e-05 0.013056" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.46e-06" ixy="0.0" ixz="-2e-08" iyy="1.42e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 3136      <visual>
 3137        <origin
 3138          xyz="0 0 0"
 3139          rpy="0 0 0" />
 3140        <geometry>
 3141          <mesh
 3142            filename="meshes/right_finger1_link3.STL" />
 3143        </geometry>
 3144        <material
 3145          name="">
 3146          <color
 3147            rgba="0.2078 0.2078 0.2078 1" />
 3148        </material>
 3149      </visual>
 3150      <collision>
 3151        <origin
 3152          xyz="0 0 0"
 3153          rpy="0 0 0" />
 3154        <geometry>
 3155          <mesh
 3156            filename="meshes/right_finger1_link3.STL" />
 3157        </geometry>
 3158      </collision>
 3159    </link>
 3160    <joint
 3161      name="right_finger1_joint3"
 3162      type="revolute">
 3163      <origin
 3164        xyz="0.00018873 -0.0009916 0.034664"
 3165        rpy="0.049049 0.017311 -1.9085" />
 3166      <parent
 3167        link="right_finger1_link2" />
 3168      <child
 3169        link="right_finger1_link3" />
 3170      <axis
 3171        xyz="0 1 0" />
 3172      <limit
 3173        lower="-0.4642"
 3174        upper="1.5623"
 3175        effort="0.1888"
 3176        velocity="12.86307659" />
 3177    </joint>
 3178    <link
 3179      name="right_finger1_link4">
 3180      <inertial><origin xyz="-0.0011922 0.00023589 0.0082118" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.18e-06" ixy="0.0" ixz="1.2e-07" iyy="1.25e-06" iyz="0.0" izz="5.1e-07"/></inertial>
 3181      <visual>
 3182        <origin
 3183          xyz="0 0 0"
 3184          rpy="0 0 0" />
 3185        <geometry>
 3186          <mesh
 3187            filename="meshes/right_finger1_link4.STL" />
 3188        </geometry>
 3189        <material
 3190          name="">
 3191          <color
 3192            rgba="0.2078 0.2078 0.2078 1" />
 3193        </material>
 3194      </visual>
 3195      <collision>
 3196        <origin
 3197          xyz="0 0 0"
 3198          rpy="0 0 0" />
 3199        <geometry>
 3200          <mesh
 3201            filename="meshes/right_finger1_link4.STL" />
 3202        </geometry>
 3203      </collision>
 3204    </link>
 3205    <joint
 3206      name="right_finger1_joint4"
 3207      type="revolute">
 3208      <origin
 3209        xyz="0 -0.00025 0.0295"
 3210        rpy="0 0 0" />
 3211      <parent
 3212        link="right_finger1_link3" />
 3213      <child
 3214        link="right_finger1_link4" />
 3215      <axis
 3216        xyz="0 1 0" />
 3217      <limit
 3218        lower="-0.4699"
 3219        upper="1.5568"
 3220        effort="0.1468"
 3221        velocity="13.57866158" />
 3222    </joint>
 3223    <link
 3224      name="right_finger1_tip_link">
 3225      <inertial><origin xyz="-0.00018237 -3.9481e-06 -0.0041777" rpy="0 0 0"/><mass value="0.0041"/><inertia ixx="5.5e-07" ixy="0.0" ixz="2e-08" iyy="5.2e-07" iyz="0.0" izz="2.7e-07"/></inertial>
 3226      <visual>
 3227        <origin
 3228          xyz="0 0 0"
 3229          rpy="0 0 0" />
 3230        <geometry>
 3231          <mesh
 3232            filename="meshes/right_finger1_tip_link.STL" />
 3233        </geometry>
 3234        <material
 3235          name="">
 3236          <color
 3237            rgba="0.2078 0.2078 0.2078 1" />
 3238        </material>
 3239      </visual>
 3240      <collision>
 3241        <origin
 3242          xyz="0 0 0"
 3243          rpy="0 0 0" />
 3244        <geometry>
 3245          <mesh
 3246            filename="meshes/right_finger1_tip_link.STL" />
 3247        </geometry>
 3248      </collision>
 3249    </link>
 3250    <joint
 3251      name="right_finger1_tip_fixed"
 3252      type="fixed">
 3253      <origin
 3254        xyz="-0.0011048 0.00023218 0.0283"
 3255        rpy="0 0 0" />
 3256      <parent
 3257        link="right_finger1_link4" />
 3258      <child
 3259        link="right_finger1_tip_link" />
 3260      <axis
 3261        xyz="0 0 0" />
 3262    </joint>
 3263    <link
 3264      name="right_finger2_link1">
 3265      <inertial><origin xyz="-0.0013291 -3.2911e-08 0.00031987" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 3266      <visual>
 3267        <origin
 3268          xyz="0 0 0"
 3269          rpy="0 0 0" />
 3270        <geometry>
 3271          <mesh
 3272            filename="meshes/right_finger2_link1.STL" />
 3273        </geometry>
 3274        <material
 3275          name="">
 3276          <color
 3277            rgba="0.2078 0.2078 0.2078 1" />
 3278        </material>
 3279      </visual>
 3280      <collision>
 3281        <origin
 3282          xyz="0 0 0"
 3283          rpy="0 0 0" />
 3284        <geometry>
 3285          <mesh
 3286            filename="meshes/right_finger2_link1.STL" />
 3287        </geometry>
 3288      </collision>
 3289    </link>
 3290    <joint
 3291      name="right_finger2_joint1"
 3292      type="revolute">
 3293      <origin
 3294        xyz="-0.0058701 0.029434 0.091917"
 3295        rpy="-0.11071 -0.071139 -0.21822" />
 3296      <parent
 3297        link="right_palm_link" />
 3298      <child
 3299        link="right_finger2_link1" />
 3300      <axis
 3301        xyz="0 1 0" />
 3302      <limit
 3303        lower="-0.1585"
 3304        upper="1.5604"
 3305        effort="0.6188"
 3306        velocity="8.203047484" />
 3307    </joint>
 3308    <link
 3309      name="right_finger2_link2">
 3310      <inertial><origin xyz="-0.0061577 -4.1189e-07 0.020911" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 3311      <visual>
 3312        <origin
 3313          xyz="0 0 0"
 3314          rpy="0 0 0" />
 3315        <geometry>
 3316          <mesh
 3317            filename="meshes/right_finger2_link2.STL" />
 3318        </geometry>
 3319        <material
 3320          name="">
 3321          <color
 3322            rgba="0.2078 0.2078 0.2078 1" />
 3323        </material>
 3324      </visual>
 3325      <collision>
 3326        <origin
 3327          xyz="0 0 0"
 3328          rpy="0 0 0" />
 3329        <geometry>
 3330          <mesh
 3331            filename="meshes/right_finger2_link2.STL" />
 3332        </geometry>
 3333      </collision>
 3334    </link>
 3335    <joint
 3336      name="right_finger2_joint2"
 3337      type="revolute">
 3338      <origin
 3339        xyz="0.0022 0 0.004"
 3340        rpy="0 0 0" />
 3341      <parent
 3342        link="right_finger2_link1" />
 3343      <child
 3344        link="right_finger2_link2" />
 3345      <axis
 3346        xyz="-1 0 0" />
 3347      <limit
 3348        lower="-0.37"
 3349        upper="0.37"
 3350        effort="0.1822"
 3351        velocity="8.115781022" />
 3352    </joint>
 3353    <link
 3354      name="right_finger2_link3">
 3355      <inertial><origin xyz="-0.0011668 4.1873e-06 0.026893" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 3356      <visual>
 3357        <origin
 3358          xyz="0 0 0"
 3359          rpy="0 0 0" />
 3360        <geometry>
 3361          <mesh
 3362            filename="meshes/right_finger2_link3.STL" />
 3363        </geometry>
 3364        <material
 3365          name="">
 3366          <color
 3367            rgba="0.2078 0.2078 0.2078 1" />
 3368        </material>
 3369      </visual>
 3370      <collision>
 3371        <origin
 3372          xyz="0 0 0"
 3373          rpy="0 0 0" />
 3374        <geometry>
 3375          <mesh
 3376            filename="meshes/right_finger2_link3.STL" />
 3377        </geometry>
 3378      </collision>
 3379    </link>
 3380    <joint
 3381      name="right_finger2_joint3"
 3382      type="revolute">
 3383      <origin
 3384        xyz="-0.0047503 0 0.043618"
 3385        rpy="0 0 -0.00026861" />
 3386      <parent
 3387        link="right_finger2_link2" />
 3388      <child
 3389        link="right_finger2_link3" />
 3390      <axis
 3391        xyz="-0 1 -0" />
 3392      <limit
 3393        lower="-0.4777"
 3394        upper="1.5485"
 3395        effort="0.2251"
 3396        velocity="12.86307659" />
 3397    </joint>
 3398    <link
 3399      name="right_finger2_link4">
 3400      <inertial><origin xyz="-0.00089438 1.7042e-05 0.0053518" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 3401      <visual>
 3402        <origin
 3403          xyz="0 0 0"
 3404          rpy="0 0 0" />
 3405        <geometry>
 3406          <mesh
 3407            filename="meshes/right_finger2_link4.STL" />
 3408        </geometry>
 3409        <material
 3410          name="">
 3411          <color
 3412            rgba="0.2078 0.2078 0.2078 1" />
 3413        </material>
 3414      </visual>
 3415      <collision>
 3416        <origin
 3417          xyz="0 0 0"
 3418          rpy="0 0 0" />
 3419        <geometry>
 3420          <mesh
 3421            filename="meshes/right_finger2_link4.STL" />
 3422        </geometry>
 3423      </collision>
 3424    </link>
 3425    <joint
 3426      name="right_finger2_joint4"
 3427      type="revolute">
 3428      <origin
 3429        xyz="0 0 0.0295"
 3430        rpy="0 0 0" />
 3431      <parent
 3432        link="right_finger2_link3" />
 3433      <child
 3434        link="right_finger2_link4" />
 3435      <axis
 3436        xyz="-0 1 -0" />
 3437      <limit
 3438        lower="-0.4683"
 3439        upper="1.5753"
 3440        effort="0.2170"
 3441        velocity="13.57866158" />
 3442    </joint>
 3443    <link
 3444      name="right_finger2_tip_link">
 3445      <inertial><origin xyz="-0.00020111 3.8638e-06 -0.009311" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 3446      <visual>
 3447        <origin
 3448          xyz="0 0 0"
 3449          rpy="0 0 0" />
 3450        <geometry>
 3451          <mesh
 3452            filename="meshes/right_finger2_tip_link.STL" />
 3453        </geometry>
 3454        <material
 3455          name="">
 3456          <color
 3457            rgba="0.2078 0.2078 0.2078 1" />
 3458        </material>
 3459      </visual>
 3460      <collision>
 3461        <origin
 3462          xyz="0 0 0"
 3463          rpy="0 0 0" />
 3464        <geometry>
 3465          <mesh
 3466            filename="meshes/right_finger2_tip_link.STL" />
 3467        </geometry>
 3468      </collision>
 3469    </link>
 3470    <joint
 3471      name="right_finger2_tip_fixed"
 3472      type="fixed">
 3473      <origin
 3474        xyz="-0.00105 0 0.0274"
 3475        rpy="0 0 0" />
 3476      <parent
 3477        link="right_finger2_link4" />
 3478      <child
 3479        link="right_finger2_tip_link" />
 3480      <axis
 3481        xyz="0 0 0" />
 3482    </joint>
 3483    <link
 3484      name="right_finger3_link1">
 3485      <inertial><origin xyz="-0.0013291 3.4987e-09 0.00031994" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 3486      <visual>
 3487        <origin
 3488          xyz="0 0 0"
 3489          rpy="0 0 0" />
 3490        <geometry>
 3491          <mesh
 3492            filename="meshes/right_finger3_link1.STL" />
 3493        </geometry>
 3494        <material
 3495          name="">
 3496          <color
 3497            rgba="0.2078 0.2078 0.2078 1" />
 3498        </material>
 3499      </visual>
 3500      <collision>
 3501        <origin
 3502          xyz="0 0 0"
 3503          rpy="0 0 0" />
 3504        <geometry>
 3505          <mesh
 3506            filename="meshes/right_finger3_link1.STL" />
 3507        </geometry>
 3508      </collision>
 3509    </link>
 3510    <joint
 3511      name="right_finger3_joint1"
 3512      type="revolute">
 3513      <origin
 3514        xyz="-0.01046 0.0074615 0.089544"
 3515        rpy="-5.0886E-05 -0.087266 0.00058387" />
 3516      <parent
 3517        link="right_palm_link" />
 3518      <child
 3519        link="right_finger3_link1" />
 3520      <axis
 3521        xyz="0 1 0" />
 3522      <limit
 3523        lower="-0.1644"
 3524        upper="1.5516"
 3525        effort="0.6494"
 3526        velocity="8.203047484" />
 3527    </joint>
 3528    <link
 3529      name="right_finger3_link2">
 3530      <inertial><origin xyz="-0.0061576 -4.1651e-07 0.020911" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 3531      <visual>
 3532        <origin
 3533          xyz="0 0 0"
 3534          rpy="0 0 0" />
 3535        <geometry>
 3536          <mesh
 3537            filename="meshes/right_finger3_link2.STL" />
 3538        </geometry>
 3539        <material
 3540          name="">
 3541          <color
 3542            rgba="0.2078 0.2078 0.2078 1" />
 3543        </material>
 3544      </visual>
 3545      <collision>
 3546        <origin
 3547          xyz="0 0 0"
 3548          rpy="0 0 0" />
 3549        <geometry>
 3550          <mesh
 3551            filename="meshes/right_finger3_link2.STL" />
 3552        </geometry>
 3553      </collision>
 3554    </link>
 3555    <joint
 3556      name="right_finger3_joint2"
 3557      type="revolute">
 3558      <origin
 3559        xyz="0.0022 0 0.004"
 3560        rpy="0 0 0" />
 3561      <parent
 3562        link="right_finger3_link1" />
 3563      <child
 3564        link="right_finger3_link2" />
 3565      <axis
 3566        xyz="-1 0 0" />
 3567      <limit
 3568        lower="-0.37"
 3569        upper="0.37"
 3570        effort="0.1827"
 3571        velocity="8.115781022" />
 3572    </joint>
 3573    <link
 3574      name="right_finger3_link3">
 3575      <inertial><origin xyz="-0.0011214 4.331e-06 0.015763" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 3576      <visual>
 3577        <origin
 3578          xyz="0 0 0"
 3579          rpy="0 0 0" />
 3580        <geometry>
 3581          <mesh
 3582            filename="meshes/right_finger3_link3.STL" />
 3583        </geometry>
 3584        <material
 3585          name="">
 3586          <color
 3587            rgba="0.2078 0.2078 0.2078 1" />
 3588        </material>
 3589      </visual>
 3590      <collision>
 3591        <origin
 3592          xyz="0 0 0"
 3593          rpy="0 0 0" />
 3594        <geometry>
 3595          <mesh
 3596            filename="meshes/right_finger3_link3.STL" />
 3597        </geometry>
 3598      </collision>
 3599    </link>
 3600    <joint
 3601      name="right_finger3_joint3"
 3602      type="revolute">
 3603      <origin
 3604        xyz="-0.00475 0 0.043618"
 3605        rpy="0 0 -0.00026861" />
 3606      <parent
 3607        link="right_finger3_link2" />
 3608      <child
 3609        link="right_finger3_link3" />
 3610      <axis
 3611        xyz="-0 1 -0" />
 3612      <limit
 3613        lower="-0.4739"
 3614        upper="1.5512"
 3615        effort="0.2078"
 3616        velocity="12.86307659" />
 3617    </joint>
 3618    <link
 3619      name="right_finger3_link4">
 3620      <inertial><origin xyz="-0.00089436 1.7049e-05 0.0053518" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 3621      <visual>
 3622        <origin
 3623          xyz="0 0 0"
 3624          rpy="0 0 0" />
 3625        <geometry>
 3626          <mesh
 3627            filename="meshes/right_finger3_link4.STL" />
 3628        </geometry>
 3629        <material
 3630          name="">
 3631          <color
 3632            rgba="0.2078 0.2078 0.2078 1" />
 3633        </material>
 3634      </visual>
 3635      <collision>
 3636        <origin
 3637          xyz="0 0 0"
 3638          rpy="0 0 0" />
 3639        <geometry>
 3640          <mesh
 3641            filename="meshes/right_finger3_link4.STL" />
 3642        </geometry>
 3643      </collision>
 3644    </link>
 3645    <joint
 3646      name="right_finger3_joint4"
 3647      type="revolute">
 3648      <origin
 3649        xyz="0 0 0.0295"
 3650        rpy="0 0 0" />
 3651      <parent
 3652        link="right_finger3_link3" />
 3653      <child
 3654        link="right_finger3_link4" />
 3655      <axis
 3656        xyz="-0 1 -0" />
 3657      <limit
 3658        lower="-0.4684"
 3659        upper="1.5745"
 3660        effort="0.2018"
 3661        velocity="13.57866158" />
 3662    </joint>
 3663    <link
 3664      name="right_finger3_tip_link">
 3665      <inertial><origin xyz="-0.00020328 1.4971e-06 -0.008611" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 3666      <visual>
 3667        <origin
 3668          xyz="0 0 0"
 3669          rpy="0 0 0" />
 3670        <geometry>
 3671          <mesh
 3672            filename="meshes/right_finger3_tip_link.STL" />
 3673        </geometry>
 3674        <material
 3675          name="">
 3676          <color
 3677            rgba="0.2078 0.2078 0.2078 1" />
 3678        </material>
 3679      </visual>
 3680      <collision>
 3681        <origin
 3682          xyz="0 0 0"
 3683          rpy="0 0 0" />
 3684        <geometry>
 3685          <mesh
 3686            filename="meshes/right_finger3_tip_link.STL" />
 3687        </geometry>
 3688      </collision>
 3689    </link>
 3690    <joint
 3691      name="right_finger3_tip_fixed"
 3692      type="fixed">
 3693      <origin
 3694        xyz="-0.0010491 0 0.0267"
 3695        rpy="0 0 0" />
 3696      <parent
 3697        link="right_finger3_link4" />
 3698      <child
 3699        link="right_finger3_tip_link" />
 3700      <axis
 3701        xyz="0 0 0" />
 3702    </joint>
 3703    <link
 3704      name="right_finger4_link1">
 3705      <inertial><origin xyz="-0.0013291 1.0048e-08 0.00031995" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 3706      <visual>
 3707        <origin
 3708          xyz="0 0 0"
 3709          rpy="0 0 0" />
 3710        <geometry>
 3711          <mesh
 3712            filename="meshes/right_finger4_link1.STL" />
 3713        </geometry>
 3714        <material
 3715          name="">
 3716          <color
 3717            rgba="0.2078 0.2078 0.2078 1" />
 3718        </material>
 3719      </visual>
 3720      <collision>
 3721        <origin
 3722          xyz="0 0 0"
 3723          rpy="0 0 0" />
 3724        <geometry>
 3725          <mesh
 3726            filename="meshes/right_finger4_link1.STL" />
 3727        </geometry>
 3728      </collision>
 3729    </link>
 3730    <joint
 3731      name="right_finger4_joint1"
 3732      type="revolute">
 3733      <origin
 3734        xyz="-0.0076649 -0.013712 0.084429"
 3735        rpy="0.090375 -0.083436 0.047127" />
 3736      <parent
 3737        link="right_palm_link" />
 3738      <child
 3739        link="right_finger4_link1" />
 3740      <axis
 3741        xyz="-0 1 -0" />
 3742      <limit
 3743        lower="-0.1554"
 3744        upper="1.5585"
 3745        effort="0.6389"
 3746        velocity="8.203047484" />
 3747    </joint>
 3748    <link
 3749      name="right_finger4_link2">
 3750      <inertial><origin xyz="-0.0061576 -4.1601e-07 0.020911" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 3751      <visual>
 3752        <origin
 3753          xyz="0 0 0"
 3754          rpy="0 0 0" />
 3755        <geometry>
 3756          <mesh
 3757            filename="meshes/right_finger4_link2.STL" />
 3758        </geometry>
 3759        <material
 3760          name="">
 3761          <color
 3762            rgba="0.2078 0.2078 0.2078 1" />
 3763        </material>
 3764      </visual>
 3765      <collision>
 3766        <origin
 3767          xyz="0 0 0"
 3768          rpy="0 0 0" />
 3769        <geometry>
 3770          <mesh
 3771            filename="meshes/right_finger4_link2.STL" />
 3772        </geometry>
 3773      </collision>
 3774    </link>
 3775    <joint
 3776      name="right_finger4_joint2"
 3777      type="revolute">
 3778      <origin
 3779        xyz="0.0022 0 0.004"
 3780        rpy="0 0 0" />
 3781      <parent
 3782        link="right_finger4_link1" />
 3783      <child
 3784        link="right_finger4_link2" />
 3785      <axis
 3786        xyz="-1 0 0" />
 3787      <limit
 3788        lower="-0.37"
 3789        upper="0.37"
 3790        effort="0.1832"
 3791        velocity="8.115781022" />
 3792    </joint>
 3793    <link
 3794      name="right_finger4_link3">
 3795      <inertial><origin xyz="-0.0011214 4.3494e-06 0.015763" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 3796      <visual>
 3797        <origin
 3798          xyz="0 0 0"
 3799          rpy="0 0 0" />
 3800        <geometry>
 3801          <mesh
 3802            filename="meshes/right_finger4_link3.STL" />
 3803        </geometry>
 3804        <material
 3805          name="">
 3806          <color
 3807            rgba="0.2078 0.2078 0.2078 1" />
 3808        </material>
 3809      </visual>
 3810      <collision>
 3811        <origin
 3812          xyz="0 0 0"
 3813          rpy="0 0 0" />
 3814        <geometry>
 3815          <mesh
 3816            filename="meshes/right_finger4_link3.STL" />
 3817        </geometry>
 3818      </collision>
 3819    </link>
 3820    <joint
 3821      name="right_finger4_joint3"
 3822      type="revolute">
 3823      <origin
 3824        xyz="-0.00475 0 0.043618"
 3825        rpy="0 0 -0.00026861" />
 3826      <parent
 3827        link="right_finger4_link2" />
 3828      <child
 3829        link="right_finger4_link3" />
 3830      <axis
 3831        xyz="-0 1 -0" />
 3832      <limit
 3833        lower="-0.4765"
 3834        upper="1.5487"
 3835        effort="0.2249"
 3836        velocity="12.86307659" />
 3837    </joint>
 3838    <link
 3839      name="right_finger4_link4">
 3840      <inertial><origin xyz="-0.00089436 1.7058e-05 0.0053518" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 3841      <visual>
 3842        <origin
 3843          xyz="0 0 0"
 3844          rpy="0 0 0" />
 3845        <geometry>
 3846          <mesh
 3847            filename="meshes/right_finger4_link4.STL" />
 3848        </geometry>
 3849        <material
 3850          name="">
 3851          <color
 3852            rgba="0.2078 0.2078 0.2078 1" />
 3853        </material>
 3854      </visual>
 3855      <collision>
 3856        <origin
 3857          xyz="0 0 0"
 3858          rpy="0 0 0" />
 3859        <geometry>
 3860          <mesh
 3861            filename="meshes/right_finger4_link4.STL" />
 3862        </geometry>
 3863      </collision>
 3864    </link>
 3865    <joint
 3866      name="right_finger4_joint4"
 3867      type="revolute">
 3868      <origin
 3869        xyz="0 0 0.0295"
 3870        rpy="0 0 0" />
 3871      <parent
 3872        link="right_finger4_link3" />
 3873      <child
 3874        link="right_finger4_link4" />
 3875      <axis
 3876        xyz="-0 1 -0" />
 3877      <limit
 3878        lower="-0.4777"
 3879        upper="1.5634"
 3880        effort="0.2044"
 3881        velocity="13.57866158" />
 3882    </joint>
 3883    <link
 3884      name="right_finger4_tip_link">
 3885      <inertial><origin xyz="-0.00020322 1.528e-06 -0.0086106" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 3886      <visual>
 3887        <origin
 3888          xyz="0 0 0"
 3889          rpy="0 0 0" />
 3890        <geometry>
 3891          <mesh
 3892            filename="meshes/right_finger4_tip_link.STL" />
 3893        </geometry>
 3894        <material
 3895          name="">
 3896          <color
 3897            rgba="0.2078 0.2078 0.2078 1" />
 3898        </material>
 3899      </visual>
 3900      <collision>
 3901        <origin
 3902          xyz="0 0 0"
 3903          rpy="0 0 0" />
 3904        <geometry>
 3905          <mesh
 3906            filename="meshes/right_finger4_tip_link.STL" />
 3907        </geometry>
 3908      </collision>
 3909    </link>
 3910    <joint
 3911      name="right_finger4_tip_fixed"
 3912      type="fixed">
 3913      <origin
 3914        xyz="-0.0010528 0 0.0267"
 3915        rpy="0 0 0" />
 3916      <parent
 3917        link="right_finger4_link4" />
 3918      <child
 3919        link="right_finger4_tip_link" />
 3920      <axis
 3921        xyz="0 0 0" />
 3922    </joint>
 3923    <link
 3924      name="right_finger5_link1">
 3925      <inertial><origin xyz="-0.0013291 1.7235e-08 0.00031997" rpy="0 0 0"/><mass value="0.0032"/><inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/></inertial>
 3926      <visual>
 3927        <origin
 3928          xyz="0 0 0"
 3929          rpy="0 0 0" />
 3930        <geometry>
 3931          <mesh
 3932            filename="meshes/right_finger5_link1.STL" />
 3933        </geometry>
 3934        <material
 3935          name="">
 3936          <color
 3937            rgba="0.2078 0.2078 0.2078 1" />
 3938        </material>
 3939      </visual>
 3940      <collision>
 3941        <origin
 3942          xyz="0 0 0"
 3943          rpy="0 0 0" />
 3944        <geometry>
 3945          <mesh
 3946            filename="meshes/right_finger5_link1.STL" />
 3947        </geometry>
 3948      </collision>
 3949    </link>
 3950    <joint
 3951      name="right_finger5_joint1"
 3952      type="revolute">
 3953      <origin
 3954        xyz="-0.0022687 -0.034001 0.074281"
 3955        rpy="0.19248 -0.092517 0.15767" />
 3956      <parent
 3957        link="right_palm_link" />
 3958      <child
 3959        link="right_finger5_link1" />
 3960      <axis
 3961        xyz="0 1 0" />
 3962      <limit
 3963        lower="-0.1626"
 3964        upper="1.5585"
 3965        effort="0.6441"
 3966        velocity="8.203047484" />
 3967    </joint>
 3968    <link
 3969      name="right_finger5_link2">
 3970      <inertial><origin xyz="-0.0061576 -4.1475e-07 0.020911" rpy="0 0 0"/><mass value="0.033"/><inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/></inertial>
 3971      <visual>
 3972        <origin
 3973          xyz="0 0 0"
 3974          rpy="0 0 0" />
 3975        <geometry>
 3976          <mesh
 3977            filename="meshes/right_finger5_link2.STL" />
 3978        </geometry>
 3979        <material
 3980          name="">
 3981          <color
 3982            rgba="0.2078 0.2078 0.2078 1" />
 3983        </material>
 3984      </visual>
 3985      <collision>
 3986        <origin
 3987          xyz="0 0 0"
 3988          rpy="0 0 0" />
 3989        <geometry>
 3990          <mesh
 3991            filename="meshes/right_finger5_link2.STL" />
 3992        </geometry>
 3993      </collision>
 3994    </link>
 3995    <joint
 3996      name="right_finger5_joint2"
 3997      type="revolute">
 3998      <origin
 3999        xyz="0.0022 0 0.004"
 4000        rpy="0 0 0" />
 4001      <parent
 4002        link="right_finger5_link1" />
 4003      <child
 4004        link="right_finger5_link2" />
 4005      <axis
 4006        xyz="-1 0 0" />
 4007      <limit
 4008        lower="-0.37"
 4009        upper="0.37"
 4010        effort="0.1798"
 4011        velocity="8.115781022" />
 4012    </joint>
 4013    <link
 4014      name="right_finger5_link3">
 4015      <inertial><origin xyz="-0.0011214 4.3703e-06 0.015763" rpy="0 0 0"/><mass value="0.0165"/><inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/></inertial>
 4016      <visual>
 4017        <origin
 4018          xyz="0 0 0"
 4019          rpy="0 0 0" />
 4020        <geometry>
 4021          <mesh
 4022            filename="meshes/right_finger5_link3.STL" />
 4023        </geometry>
 4024        <material
 4025          name="">
 4026          <color
 4027            rgba="0.2078 0.2078 0.2078 1" />
 4028        </material>
 4029      </visual>
 4030      <collision>
 4031        <origin
 4032          xyz="0 0 0"
 4033          rpy="0 0 0" />
 4034        <geometry>
 4035          <mesh
 4036            filename="meshes/right_finger5_link3.STL" />
 4037        </geometry>
 4038      </collision>
 4039    </link>
 4040    <joint
 4041      name="right_finger5_joint3"
 4042      type="revolute">
 4043      <origin
 4044        xyz="-0.00475 0 0.043618"
 4045        rpy="0 0 -0.00026861" />
 4046      <parent
 4047        link="right_finger5_link2" />
 4048      <child
 4049        link="right_finger5_link3" />
 4050      <axis
 4051        xyz="-0 1 -0" />
 4052      <limit
 4053        lower="-0.4768"
 4054        upper="1.5490"
 4055        effort="0.2384"
 4056        velocity="12.86307659" />
 4057    </joint>
 4058    <link
 4059      name="right_finger5_link4">
 4060      <inertial><origin xyz="-0.00089437 1.7063e-05 0.0053518" rpy="0 0 0"/><mass value="0.014"/><inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/></inertial>
 4061      <visual>
 4062        <origin
 4063          xyz="0 0 0"
 4064          rpy="0 0 0" />
 4065        <geometry>
 4066          <mesh
 4067            filename="meshes/right_finger5_link4.STL" />
 4068        </geometry>
 4069        <material
 4070          name="">
 4071          <color
 4072            rgba="0.2078 0.2078 0.2078 1" />
 4073        </material>
 4074      </visual>
 4075      <collision>
 4076        <origin
 4077          xyz="0 0 0"
 4078          rpy="0 0 0" />
 4079        <geometry>
 4080          <mesh
 4081            filename="meshes/right_finger5_link4.STL" />
 4082        </geometry>
 4083      </collision>
 4084    </link>
 4085    <joint
 4086      name="right_finger5_joint4"
 4087      type="revolute">
 4088      <origin
 4089        xyz="0 0 0.0295"
 4090        rpy="0 0 0" />
 4091      <parent
 4092        link="right_finger5_link3" />
 4093      <child
 4094        link="right_finger5_link4" />
 4095      <axis
 4096        xyz="-0 1 -0" />
 4097      <limit
 4098        lower="-0.4683"
 4099        upper="1.5735"
 4100        effort="0.1866"
 4101        velocity="13.57866158" />
 4102    </joint>
 4103    <link
 4104      name="right_finger5_tip_link">
 4105      <inertial><origin xyz="-0.00020332 1.4872e-06 -0.0086111" rpy="0 0 0"/><mass value="0.00318"/><inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/></inertial>
 4106      <visual>
 4107        <origin
 4108          xyz="0 0 0"
 4109          rpy="0 0 0" />
 4110        <geometry>
 4111          <mesh
 4112            filename="meshes/right_finger5_tip_link.STL" />
 4113        </geometry>
 4114        <material
 4115          name="">
 4116          <color
 4117            rgba="0.2078 0.2078 0.2078 1" />
 4118        </material>
 4119      </visual>
 4120      <collision>
 4121        <origin
 4122          xyz="0 0 0"
 4123          rpy="0 0 0" />
 4124        <geometry>
 4125          <mesh
 4126            filename="meshes/right_finger5_tip_link.STL" />
 4127        </geometry>
 4128      </collision>
 4129    </link>
 4130    <joint
 4131      name="right_finger5_tip_fixed"
 4132      type="fixed">
 4133      <origin
 4134        xyz="-0.0010446 1.1308E-05 0.0267"
 4135        rpy="0 0 0" />
 4136      <parent
 4137        link="right_finger5_link4" />
 4138      <child
 4139        link="right_finger5_tip_link" />
 4140      <axis
 4141        xyz="0 0 0" />
 4142    </joint>
 4143  
 4144  
 4145    <link name="head_booster_stereo_rgb_link" />
 4146    <joint name="head_booster_stereo_rgb_joint" type="fixed">
 4147      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" />
 4148      <parent link="head_pitch_link" />
 4149      <child link="head_booster_stereo_rgb_link" />
 4150    </joint>
 4151  
 4152    <link name="waist_booster_stereo_rgb_link" />
 4153    <joint name="waist_booster_stereo_rgb_joint" type="fixed">
 4154      <origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" />
 4155      <parent link="trunk" />
 4156      <child link="waist_booster_stereo_rgb_link" />
 4157    </joint>
 4158  
 4159  
 4160  </robot>
 4161  
 4162  
 4163  
 4164  
 4165  
 4166  
 4167  
 4168  
 4169  
 4170  
 4171  
 4172  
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
| 490 | xyz="0.006433 0.028992 -0.000004" | Configuration field | Sets xyz to "0.006433 0.028992 -0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 493 | value="0.156254" /&gt; | Configuration field | Sets value to "0.156254" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 495 | ixx="0.000120" | Configuration field | Sets ixx to "0.000120". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | ixy="-0.000023" | Configuration field | Sets ixy to "-0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | iyy="0.000156" | Configuration field | Sets iyy to "0.000156". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | izz="0.000216" /&gt; | Configuration field | Sets izz to "0.000216" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 502 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 503 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 504 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 507 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 508 | filename="meshes/left_wrist_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_wrist_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 510 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 511 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 513 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 515 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 516 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 517 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 518 | name="left_wrist_roll_joint" | Configuration field | Sets name to "left_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 521 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 524 | link="left_wrist_yaw_link" /&gt; | Configuration field | Sets link to "left_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 526 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 528 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 530 | lower="-1.361356817" | Configuration field | Sets lower to "-1.361356817". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | upper="0.925024504" | Configuration field | Sets upper to "0.925024504". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 537 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 538 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 539 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 540 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 541 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 542 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 543 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 544 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 547 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 548 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 549 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 552 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 553 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 556 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 557 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 558 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 559 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 560 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 561 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 562 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 563 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 564 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 565 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 566 | name="right_shoulder_pitch_link"&gt; | Configuration field | Sets name to "right_shoulder_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 568 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 569 | xyz="0.011491 -0.046750 -0.010016" | Configuration field | Sets xyz to "0.011491 -0.046750 -0.010016". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 572 | value="0.827" /&gt; | Configuration field | Sets value to "0.827" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 574 | ixx="0.000548" | Configuration field | Sets ixx to "0.000548". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | ixy="-0.000021" | Configuration field | Sets ixy to "-0.000021". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | ixz="-0.000003" | Configuration field | Sets ixz to "-0.000003". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | iyy="0.000500" | Configuration field | Sets iyy to "0.000500". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | iyz="0.000024" | Configuration field | Sets iyz to "0.000024". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | izz="0.000548" /&gt; | Configuration field | Sets izz to "0.000548" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 581 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 582 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 583 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 586 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 587 | filename="meshes/right_shoulder_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_shoulder_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 589 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 590 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 592 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 594 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 595 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 596 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 597 | name="right_shoulder_pitch_joint" | Configuration field | Sets name to "right_shoulder_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 600 | xyz="0.0615 -0.11422 0.16458" | Configuration field | Sets xyz to "0.0615 -0.11422 0.16458". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | rpy="-0.13963 0 0" /&gt; | Configuration field | Sets rpy to "-0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 603 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 605 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 607 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 609 | lower="-3.019419606" | Configuration field | Sets lower to "-3.019419606". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | upper="1.710422667" | Configuration field | Sets upper to "1.710422667". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | effort="74" | Configuration field | Sets effort to "74". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | velocity="23.45722515" /&gt; | Configuration field | Sets velocity to "23.45722515" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 614 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 615 | name="right_shoulder_roll_link"&gt; | Configuration field | Sets name to "right_shoulder_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 617 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 618 | xyz="0.010335 -0.072674 0.000074" | Configuration field | Sets xyz to "0.010335 -0.072674 0.000074". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 621 | value="0.8301" /&gt; | Configuration field | Sets value to "0.8301" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 623 | ixx="0.001117" | Configuration field | Sets ixx to "0.001117". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | ixy="0.000151" | Configuration field | Sets ixy to "0.000151". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | ixz="-0.000002" | Configuration field | Sets ixz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | iyy="0.000678" | Configuration field | Sets iyy to "0.000678". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | izz="0.001213" /&gt; | Configuration field | Sets izz to "0.001213" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 630 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 631 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 632 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 635 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 636 | filename="meshes/right_shoulder_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_shoulder_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 638 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 639 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 641 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 643 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 644 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 645 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 646 | name="right_shoulder_roll_joint" | Configuration field | Sets name to "right_shoulder_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 649 | xyz="0 -0.04926 -0.0107" | Configuration field | Sets xyz to "0 -0.04926 -0.0107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | rpy="0.13963 0 0" /&gt; | Configuration field | Sets rpy to "0.13963 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 652 | link="right_shoulder_pitch_link" /&gt; | Configuration field | Sets link to "right_shoulder_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 654 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 656 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 658 | lower="-1.518436449" | Configuration field | Sets lower to "-1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | upper="1.518436449" | Configuration field | Sets upper to "1.518436449". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 663 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 664 | name="right_elbow_pitch_link"&gt; | Configuration field | Sets name to "right_elbow_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 666 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 667 | xyz="0.006651 -0.089887 0.003695" | Configuration field | Sets xyz to "0.006651 -0.089887 0.003695". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 670 | value="0.95" /&gt; | Configuration field | Sets value to "0.95" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 672 | ixx="0.001777" | Configuration field | Sets ixx to "0.001777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | ixy="0.000017" | Configuration field | Sets ixy to "0.000017". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | ixz="-0.000010" | Configuration field | Sets ixz to "-0.000010". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | iyy="0.000580" | Configuration field | Sets iyy to "0.000580". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | iyz="-0.000064" | Configuration field | Sets iyz to "-0.000064". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | izz="0.001738" /&gt; | Configuration field | Sets izz to "0.001738" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 679 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 680 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 681 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 684 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 685 | filename="meshes/right_elbow_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_elbow_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 687 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 688 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 690 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 692 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 693 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 694 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 695 | xyz="0 0.04 0" | Configuration field | Sets xyz to "0 0.04 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 698 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 699 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | length="0.15" /&gt; | Configuration field | Sets length to "0.15" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 702 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 703 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 704 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 705 | name="right_elbow_pitch_joint" | Configuration field | Sets name to "right_elbow_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 708 | xyz="0.00662 -0.1084 0" | Configuration field | Sets xyz to "0.00662 -0.1084 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 711 | link="right_shoulder_roll_link" /&gt; | Configuration field | Sets link to "right_shoulder_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 713 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 715 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 717 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 718 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 722 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 723 | name="right_elbow_yaw_link"&gt; | Configuration field | Sets name to "right_elbow_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 725 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 726 | xyz="-0.001380 -0.061499 0.004207" | Configuration field | Sets xyz to "-0.001380 -0.061499 0.004207". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 729 | value="0.51398" /&gt; | Configuration field | Sets value to "0.51398" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 731 | ixx="0.000702" | Configuration field | Sets ixx to "0.000702". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 732 | ixy="-0.000004" | Configuration field | Sets ixy to "-0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | ixz="0.000001" | Configuration field | Sets ixz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 734 | iyy="0.000364" | Configuration field | Sets iyy to "0.000364". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | iyz="0.000110" | Configuration field | Sets iyz to "0.000110". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | izz="0.000646" /&gt; | Configuration field | Sets izz to "0.000646" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 738 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 739 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 740 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 743 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 744 | filename="meshes/right_elbow_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_elbow_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 746 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 747 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 748 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 749 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 751 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 752 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 753 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 754 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 757 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 758 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | length="0.08" /&gt; | Configuration field | Sets length to "0.08" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 761 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 762 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 763 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 764 | name="right_elbow_yaw_joint" | Configuration field | Sets name to "right_elbow_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 767 | xyz="0.0059 -0.109 0" | Configuration field | Sets xyz to "0.0059 -0.109 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 769 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 770 | link="right_elbow_pitch_link" /&gt; | Configuration field | Sets link to "right_elbow_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 772 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 774 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 776 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | upper="2.103121749" | Configuration field | Sets upper to "2.103121749". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | effort="60" | Configuration field | Sets effort to "60". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 781 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 782 | name="right_wrist_pitch_link"&gt; | Configuration field | Sets name to "right_wrist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 784 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 785 | xyz="-0.000019 -0.047083 0.001560" | Configuration field | Sets xyz to "-0.000019 -0.047083 0.001560". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 787 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 788 | value="0.58371" /&gt; | Configuration field | Sets value to "0.58371" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 790 | ixx="0.000669" | Configuration field | Sets ixx to "0.000669". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 791 | ixy="-0.000000" | Configuration field | Sets ixy to "-0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | iyy="0.000433" | Configuration field | Sets iyy to "0.000433". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | iyz="0.000007" | Configuration field | Sets iyz to "0.000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | izz="0.000593" /&gt; | Configuration field | Sets izz to "0.000593" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 796 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 797 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 798 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 799 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 802 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 803 | filename="meshes/right_wrist_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 805 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 806 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 808 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 810 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 811 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 812 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 813 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 816 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 817 | radius="0.035" | Configuration field | Sets radius to "0.035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | length="0.10" /&gt; | Configuration field | Sets length to "0.10" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 820 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 821 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 822 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 823 | name="right_wrist_pitch_joint" | Configuration field | Sets name to "right_wrist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 826 | xyz="-0.00092228 -0.094 0" | Configuration field | Sets xyz to "-0.00092228 -0.094 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 829 | link="right_elbow_yaw_link" /&gt; | Configuration field | Sets link to "right_elbow_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 831 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 833 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 835 | lower="-2.059488517" | Configuration field | Sets lower to "-2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 836 | upper="2.059488517" | Configuration field | Sets upper to "2.059488517". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 840 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 841 | name="right_wrist_yaw_link"&gt; | Configuration field | Sets name to "right_wrist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 843 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 844 | xyz="0.004067 0.001319 0.000413" | Configuration field | Sets xyz to "0.004067 0.001319 0.000413". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 847 | value="0.35861" /&gt; | Configuration field | Sets value to "0.35861" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 849 | ixx="0.000232" | Configuration field | Sets ixx to "0.000232". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | ixy="-0.000001" | Configuration field | Sets ixy to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | ixz="-0.000001" | Configuration field | Sets ixz to "-0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | iyy="0.000237" | Configuration field | Sets iyy to "0.000237". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 853 | iyz="0.000004" | Configuration field | Sets iyz to "0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | izz="0.000237" /&gt; | Configuration field | Sets izz to "0.000237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 856 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 857 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 858 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 861 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 862 | filename="meshes/right_wrist_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 864 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 865 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 867 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 869 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 870 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 871 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 872 | name="right_wrist_yaw_joint" | Configuration field | Sets name to "right_wrist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 875 | xyz="0 -0.118 0" | Configuration field | Sets xyz to "0 -0.118 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 878 | link="right_wrist_pitch_link" /&gt; | Configuration field | Sets link to "right_wrist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 880 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 882 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 884 | lower="-0.678933079" | Configuration field | Sets lower to "-0.678933079". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 885 | upper="0.748746249" | Configuration field | Sets upper to "0.748746249". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 889 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 890 | name="right_wrist_roll_link"&gt; | Configuration field | Sets name to "right_wrist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 892 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 893 | xyz="0.006433  -0.028992  -0.000004" | Configuration field | Sets xyz to "0.006433 -0.028992 -0.000004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 896 | value="0.156254" /&gt; | Configuration field | Sets value to "0.156254" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 898 | ixx="0.000120" | Configuration field | Sets ixx to "0.000120". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | ixy="0.000023" | Configuration field | Sets ixy to "0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 901 | iyy="0.000156" | Configuration field | Sets iyy to "0.000156". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 903 | izz="0.000216" /&gt; | Configuration field | Sets izz to "0.000216" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 905 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 906 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 907 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 910 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 911 | filename="meshes/right_wrist_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_wrist_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 913 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 914 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 915 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 916 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 918 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 919 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 920 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 921 | name="right_wrist_roll_joint" | Configuration field | Sets name to "right_wrist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 924 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 926 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 927 | link="right_wrist_yaw_link" /&gt; | Configuration field | Sets link to "right_wrist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 928 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 929 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 931 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 933 | lower="-0.925024504" | Configuration field | Sets lower to "-0.925024504". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | upper="1.361356817" | Configuration field | Sets upper to "1.361356817". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 935 | effort="22" | Configuration field | Sets effort to "22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | velocity="18.53539666" /&gt; | Configuration field | Sets velocity to "18.53539666" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 937 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 938 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 939 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 940 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 941 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 942 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 943 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 944 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 945 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 946 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 947 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 948 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 949 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 950 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 951 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 952 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 953 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 954 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 955 | name="waist_pitch_link"&gt; | Configuration field | Sets name to "waist_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 956 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 957 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 958 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 959 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 960 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 961 | value="0.1325" /&gt; | Configuration field | Sets value to "0.1325" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 963 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 964 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 965 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 966 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 968 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 970 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 971 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 972 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 974 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 975 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 976 | filename="meshes/waist_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 977 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 978 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 979 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 981 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 982 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 983 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 984 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 985 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 986 | name="waist_pitch_joint" | Configuration field | Sets name to "waist_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 987 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 988 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 989 | xyz="0.0583 0 -0.0745" | Configuration field | Sets xyz to "0.0583 0 -0.0745". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 991 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 992 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 993 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 994 | link="waist_pitch_link" /&gt; | Configuration field | Sets link to "waist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 995 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 996 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 997 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 998 | lower="-0.750491578" | Configuration field | Sets lower to "-0.750491578". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 999 | upper="0.558505361" | Configuration field | Sets upper to "0.558505361". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1000 | effort="138" | Configuration field | Sets effort to "138". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | velocity="11.88569221" /&gt; | Configuration field | Sets velocity to "11.88569221" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1002 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1003 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1004 | name="waist_roll_link"&gt; | Configuration field | Sets name to "waist_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1005 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1006 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1007 | xyz="0.000390 0.000105 -0.060020" | Configuration field | Sets xyz to "0.000390 0.000105 -0.060020". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1009 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1010 | value="1.62248" /&gt; | Configuration field | Sets value to "1.62248" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1011 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1012 | ixx="0.001816" | Configuration field | Sets ixx to "0.001816". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | ixz="0.000011" | Configuration field | Sets ixz to "0.000011". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1015 | iyy="0.001829" | Configuration field | Sets iyy to "0.001829". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1016 | iyz="0.000001" | Configuration field | Sets iyz to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1017 | izz="0.000987" /&gt; | Configuration field | Sets izz to "0.000987" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1018 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1019 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1020 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1021 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1023 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1024 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1025 | filename="meshes/waist_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1027 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1028 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1029 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1030 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1031 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1032 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1033 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1034 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1035 | name="waist_roll_joint" | Configuration field | Sets name to "waist_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1036 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1037 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1038 | xyz="0.0027 0 -0.008" | Configuration field | Sets xyz to "0.0027 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1041 | link="waist_pitch_link" /&gt; | Configuration field | Sets link to "waist_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1043 | link="waist_roll_link" /&gt; | Configuration field | Sets link to "waist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1045 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1046 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1047 | lower="-0.357792497" | Configuration field | Sets lower to "-0.357792497". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1048 | upper="0.357792497" | Configuration field | Sets upper to "0.357792497". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | effort="144" | Configuration field | Sets effort to "144". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1050 | velocity="9.50855376" /&gt; | Configuration field | Sets velocity to "9.50855376" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1051 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1052 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1053 | name="waist_yaw_link"&gt; | Configuration field | Sets name to "waist_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1054 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1055 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1056 | xyz="0.000386 0.000002 -0.079302" | Configuration field | Sets xyz to "0.000386 0.000002 -0.079302". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1057 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1059 | value="3.44095" /&gt; | Configuration field | Sets value to "3.44095" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1060 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1061 | ixx="0.009967" | Configuration field | Sets ixx to "0.009967". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1062 | ixy="-0.000005" | Configuration field | Sets ixy to "-0.000005". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1063 | ixz="0.000021" | Configuration field | Sets ixz to "0.000021". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1064 | iyy="0.004833" | Configuration field | Sets iyy to "0.004833". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1065 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1066 | izz="0.009439" /&gt; | Configuration field | Sets izz to "0.009439" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1067 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1068 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1069 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1070 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1071 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1073 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1074 | filename="meshes/waist_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1075 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1076 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1077 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1079 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1080 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1081 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1082 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1083 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1084 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1087 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1088 | filename="meshes/waist_yaw_link_collision.STL" /&gt; | Configuration field | Sets filename to "meshes/waist_yaw_link_collision.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1089 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1090 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1091 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1092 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1093 | name="waist_yaw_joint" | Configuration field | Sets name to "waist_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1094 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1096 | xyz="0 0 -0.0832" | Configuration field | Sets xyz to "0 0 -0.0832". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1098 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1099 | link="waist_roll_link" /&gt; | Configuration field | Sets link to "waist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1100 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1101 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1102 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1103 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1104 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1105 | lower="-2.408554368" | Configuration field | Sets lower to "-2.408554368". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1106 | upper="2.408554368" | Configuration field | Sets upper to "2.408554368". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1107 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1108 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1109 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1110 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1111 | name="left_hip_pitch_link"&gt; | Configuration field | Sets name to "left_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1112 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1113 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1114 | xyz="-0.012810 0.039172 -0.056087" | Configuration field | Sets xyz to "-0.012810 0.039172 -0.056087". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1116 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1117 | value="1.4465" /&gt; | Configuration field | Sets value to "1.4465" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1118 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1119 | ixx="0.001481" | Configuration field | Sets ixx to "0.001481". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | ixy="-0.000023" | Configuration field | Sets ixy to "-0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1121 | ixz="0.000051" | Configuration field | Sets ixz to "0.000051". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | iyy="0.001345" | Configuration field | Sets iyy to "0.001345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1123 | iyz="-0.000084" | Configuration field | Sets iyz to "-0.000084". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1124 | izz="0.001207" /&gt; | Configuration field | Sets izz to "0.001207" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1125 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1126 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1127 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1128 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1129 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1130 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1131 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1132 | filename="meshes/left_hip_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1133 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1134 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1135 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1136 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1137 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1138 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1139 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1140 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1141 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1142 | xyz="-0.006 0.040414 -0.058925" | Configuration field | Sets xyz to "-0.006 0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | rpy="0 1.5707963267948966 0" /&gt; | Configuration field | Sets rpy to "0 1.5707963267948966 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1144 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1145 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1146 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1147 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1148 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1149 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1150 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1151 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1152 | name="left_hip_pitch_joint" | Configuration field | Sets name to "left_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1155 | xyz="0 0.076211 -0.090904" | Configuration field | Sets xyz to "0 0.076211 -0.090904". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | rpy="-0.2618 0 0" /&gt; | Configuration field | Sets rpy to "-0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1157 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1158 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1159 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1160 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1161 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1162 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1163 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1164 | lower="-2.932153143" | Configuration field | Sets lower to "-2.932153143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1165 | upper="2.234021443" | Configuration field | Sets upper to "2.234021443". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1166 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1167 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1168 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1169 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1170 | name="left_hip_roll_link"&gt; | Configuration field | Sets name to "left_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1171 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1172 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1173 | xyz="0.021535 0.000342 -0.029932" | Configuration field | Sets xyz to "0.021535 0.000342 -0.029932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1176 | value="0.409" /&gt; | Configuration field | Sets value to "0.409" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1177 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1178 | ixx="0.000630" | Configuration field | Sets ixx to "0.000630". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | ixy="-0.000002" | Configuration field | Sets ixy to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1180 | ixz="0.000115" | Configuration field | Sets ixz to "0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1181 | iyy="0.000596" | Configuration field | Sets iyy to "0.000596". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1182 | iyz="-0.000002" | Configuration field | Sets iyz to "-0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | izz="0.000418" /&gt; | Configuration field | Sets izz to "0.000418" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1185 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1186 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1187 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1188 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1189 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1190 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1191 | filename="meshes/left_hip_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1193 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1194 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1195 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1196 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1197 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1198 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1199 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1200 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1201 | xyz="0.005 0.0 -0.12" | Configuration field | Sets xyz to "0.005 0.0 -0.12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1202 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1203 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1204 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1205 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | length="0.12" /&gt; | Configuration field | Sets length to "0.12" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1207 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1208 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1209 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1210 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1211 | name="left_hip_roll_joint" | Configuration field | Sets name to "left_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1212 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1214 | xyz="0 0.040414 -0.058925" | Configuration field | Sets xyz to "0 0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | rpy="0.2618 0 0" /&gt; | Configuration field | Sets rpy to "0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1216 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1217 | link="left_hip_pitch_link" /&gt; | Configuration field | Sets link to "left_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1218 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1219 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1221 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1222 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1223 | lower="-0.575958653" | Configuration field | Sets lower to "-0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1224 | upper="1.535889742" | Configuration field | Sets upper to "1.535889742". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1225 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1226 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1227 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1228 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1229 | name="left_hip_yaw_link"&gt; | Configuration field | Sets name to "left_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1230 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1231 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1232 | xyz="-0.012074 -0.0088744 -0.120867" | Configuration field | Sets xyz to "-0.012074 -0.0088744 -0.120867". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1235 | value="3.0381" /&gt; | Configuration field | Sets value to "3.0381" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1236 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1237 | ixx="0.022958" | Configuration field | Sets ixx to "0.022958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | ixy="0.000442" | Configuration field | Sets ixy to "0.000442". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1239 | ixz="0.003217" | Configuration field | Sets ixz to "0.003217". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | iyy="0.023323" | Configuration field | Sets iyy to "0.023323". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1241 | iyz="0.002324" | Configuration field | Sets iyz to "0.002324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1242 | izz="0.003711" /&gt; | Configuration field | Sets izz to "0.003711" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1243 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1244 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1245 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1246 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1247 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1248 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1249 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1250 | filename="meshes/left_hip_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_hip_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1251 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1252 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1253 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1255 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1256 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1257 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1258 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1259 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1260 | xyz="-0.025 -0.013 -0.205" | Configuration field | Sets xyz to "-0.025 -0.013 -0.205". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1261 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1262 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1263 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1264 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1265 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1266 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1267 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1268 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1269 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1270 | name="left_hip_yaw_joint" | Configuration field | Sets name to "left_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1271 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1273 | xyz="0.0052077 0 -0.069095" | Configuration field | Sets xyz to "0.0052077 0 -0.069095". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1274 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1275 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1276 | link="left_hip_roll_link" /&gt; | Configuration field | Sets link to "left_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1277 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1278 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1279 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1280 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1282 | lower="-2.757620218" | Configuration field | Sets lower to "-2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1283 | upper="2.757620218" | Configuration field | Sets upper to "2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1284 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1285 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1286 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1287 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1288 | name="left_knee_pitch_link"&gt; | Configuration field | Sets name to "left_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1290 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1291 | xyz="0.026976 0.001486 -0.136575" | Configuration field | Sets xyz to "0.026976 0.001486 -0.136575". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1292 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1293 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1294 | value="2.7266" /&gt; | Configuration field | Sets value to "2.7266" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1295 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1296 | ixx="0.016508" | Configuration field | Sets ixx to "0.016508". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1297 | ixy="-0.000114" | Configuration field | Sets ixy to "-0.000114". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1298 | ixz="-0.001286" | Configuration field | Sets ixz to "-0.001286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1299 | iyy="0.016697" | Configuration field | Sets iyy to "0.016697". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1300 | iyz="0.000509" | Configuration field | Sets iyz to "0.000509". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1301 | izz="0.002297" /&gt; | Configuration field | Sets izz to "0.002297" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1302 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1303 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1304 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1305 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1306 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1307 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1308 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1309 | filename="meshes/left_knee_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_knee_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1310 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1311 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1312 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1313 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1314 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1315 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1316 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1317 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1318 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1319 | xyz="0.026 0.0 -0.17" | Configuration field | Sets xyz to "0.026 0.0 -0.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1320 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1322 | &lt;box | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1323 | size="0.105 0.09 0.17" /&gt; | Configuration field | Sets size to "0.105 0.09 0.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1325 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1326 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1327 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1328 | name="left_knee_pitch_joint" | Configuration field | Sets name to "left_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1330 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1331 | xyz="-0.0283 0 -0.20868" | Configuration field | Sets xyz to "-0.0283 0 -0.20868". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1332 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1333 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1334 | link="left_hip_yaw_link" /&gt; | Configuration field | Sets link to "left_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1335 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1336 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1337 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1338 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1339 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1340 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1341 | upper="2.583087293" | Configuration field | Sets upper to "2.583087293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1342 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1343 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1344 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1345 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1346 | name="left_ankle_pitch_link"&gt; | Configuration field | Sets name to "left_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1348 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1349 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1350 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1351 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1352 | value="0.1274" /&gt; | Configuration field | Sets value to "0.1274" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1353 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1354 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1355 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1356 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1357 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1358 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1359 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1360 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1361 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1362 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1363 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1364 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1365 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1366 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1367 | filename="meshes/left_ankle_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1368 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1369 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1370 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1371 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1372 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1373 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1374 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1375 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1376 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1377 | name="left_ankle_pitch_joint" | Configuration field | Sets name to "left_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1378 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1379 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1380 | xyz="0.029576 0 -0.33515" | Configuration field | Sets xyz to "0.029576 0 -0.33515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1381 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1382 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1383 | link="left_knee_pitch_link" /&gt; | Configuration field | Sets link to "left_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1384 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1385 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1386 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1387 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1388 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1389 | lower="-0.837758041" | Configuration field | Sets lower to "-0.837758041". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1390 | upper="0.575958653" | Configuration field | Sets upper to "0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1391 | effort="132" | Configuration field | Sets effort to "132". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1392 | velocity="16.63996909" /&gt; | Configuration field | Sets velocity to "16.63996909" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1393 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1394 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1395 | name="left_ankle_roll_link"&gt; | Configuration field | Sets name to "left_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1396 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1397 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1398 | xyz="0.028351 -0.000058 -0.012984" | Configuration field | Sets xyz to "0.028351 -0.000058 -0.012984". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1399 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1400 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1401 | value="0.5237" /&gt; | Configuration field | Sets value to "0.5237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1402 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1403 | ixx="0.000274" | Configuration field | Sets ixx to "0.000274". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1404 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1405 | ixz="-0.000088" | Configuration field | Sets ixz to "-0.000088". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1406 | iyy="0.001677" | Configuration field | Sets iyy to "0.001677". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1407 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1408 | izz="0.001766" /&gt; | Configuration field | Sets izz to "0.001766" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1409 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1410 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1411 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1412 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1413 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1414 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1415 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1416 | filename="meshes/left_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1417 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1418 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1419 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1420 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1421 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1422 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1423 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1424 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1425 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1426 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1427 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1428 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1429 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1430 | filename="meshes/left_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1431 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1432 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1433 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1434 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1435 | name="left_ankle_roll_joint" | Configuration field | Sets name to "left_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1436 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1437 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1438 | xyz="0 0 -0.008" | Configuration field | Sets xyz to "0 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1439 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1440 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1441 | link="left_ankle_pitch_link" /&gt; | Configuration field | Sets link to "left_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1442 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1443 | link="left_ankle_roll_link" /&gt; | Configuration field | Sets link to "left_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1444 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1445 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1446 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1447 | lower="-0.314159265" | Configuration field | Sets lower to "-0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1448 | upper="0.314159265" | Configuration field | Sets upper to "0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1449 | effort="72" | Configuration field | Sets effort to "72". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1450 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1451 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1452 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1453 | name="right_hip_pitch_link"&gt; | Configuration field | Sets name to "right_hip_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1454 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1455 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1456 | xyz="-0.012810 -0.039172 -0.056087" | Configuration field | Sets xyz to "-0.012810 -0.039172 -0.056087". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1457 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1458 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1459 | value="1.4465" /&gt; | Configuration field | Sets value to "1.4465" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1460 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1461 | ixx="0.001481" | Configuration field | Sets ixx to "0.001481". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1462 | ixy="0.000023" | Configuration field | Sets ixy to "0.000023". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1463 | ixz="0.000051" | Configuration field | Sets ixz to "0.000051". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1464 | iyy="0.001345" | Configuration field | Sets iyy to "0.001345". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1465 | iyz="0.000084" | Configuration field | Sets iyz to "0.000084". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1466 | izz="0.001207" /&gt; | Configuration field | Sets izz to "0.001207" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1467 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1468 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1469 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1470 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1471 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1472 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1473 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1474 | filename="meshes/right_hip_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1475 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1476 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1477 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1478 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1479 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1480 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1481 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1482 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1483 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1484 | xyz="-0.006 -0.040414 -0.058925" | Configuration field | Sets xyz to "-0.006 -0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1485 | rpy="0 1.5707963267948966 0" /&gt; | Configuration field | Sets rpy to "0 1.5707963267948966 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1486 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1487 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1488 | radius="0.04" | Configuration field | Sets radius to "0.04". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1489 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1490 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1491 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1492 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1493 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1494 | name="right_hip_pitch_joint" | Configuration field | Sets name to "right_hip_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1495 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1496 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1497 | xyz="0 -0.076211 -0.090904" | Configuration field | Sets xyz to "0 -0.076211 -0.090904". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1498 | rpy="0.2618 0 0" /&gt; | Configuration field | Sets rpy to "0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1499 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1500 | link="waist_yaw_link" /&gt; | Configuration field | Sets link to "waist_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1501 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1502 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1503 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1504 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1505 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1506 | lower="-2.932153143" | Configuration field | Sets lower to "-2.932153143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1507 | upper="2.234021443" | Configuration field | Sets upper to "2.234021443". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1508 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1509 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1510 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1511 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1512 | name="right_hip_roll_link"&gt; | Configuration field | Sets name to "right_hip_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1513 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1514 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1515 | xyz="0.021535 -0.000342 -0.029932" | Configuration field | Sets xyz to "0.021535 -0.000342 -0.029932". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1516 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1517 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1518 | value="0.409" /&gt; | Configuration field | Sets value to "0.409" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1519 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1520 | ixx="0.000630" | Configuration field | Sets ixx to "0.000630". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1521 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1522 | ixz="0.000115" | Configuration field | Sets ixz to "0.000115". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1523 | iyy="0.000596" | Configuration field | Sets iyy to "0.000596". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1524 | iyz="0.000002" | Configuration field | Sets iyz to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1525 | izz="0.000418" /&gt; | Configuration field | Sets izz to "0.000418" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1526 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1527 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1528 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1529 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1530 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1531 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1532 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1533 | filename="meshes/right_hip_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1534 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1535 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1536 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1537 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1538 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1539 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1540 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1541 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1542 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1543 | xyz="0.005 0.0 -0.12" | Configuration field | Sets xyz to "0.005 0.0 -0.12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1544 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1545 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1546 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1547 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1548 | length="0.12" /&gt; | Configuration field | Sets length to "0.12" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1549 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1550 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1551 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1552 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1553 | name="right_hip_roll_joint" | Configuration field | Sets name to "right_hip_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1554 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1555 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1556 | xyz="0 -0.040414 -0.058925" | Configuration field | Sets xyz to "0 -0.040414 -0.058925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1557 | rpy="-0.2618 0 0" /&gt; | Configuration field | Sets rpy to "-0.2618 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1558 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1559 | link="right_hip_pitch_link" /&gt; | Configuration field | Sets link to "right_hip_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1560 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1561 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1562 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1563 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1564 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1565 | lower="-1.535889742" | Configuration field | Sets lower to "-1.535889742". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1566 | upper="0.575958653" | Configuration field | Sets upper to "0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1567 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1568 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1569 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1570 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1571 | name="right_hip_yaw_link"&gt; | Configuration field | Sets name to "right_hip_yaw_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1572 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1573 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1574 | xyz="-0.012074 0.0088744 -0.120867" | Configuration field | Sets xyz to "-0.012074 0.0088744 -0.120867". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1575 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1576 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1577 | value="3.0381" /&gt; | Configuration field | Sets value to "3.0381" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1578 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1579 | ixx="0.022958" | Configuration field | Sets ixx to "0.022958". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1580 | ixy="-0.000442" | Configuration field | Sets ixy to "-0.000442". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1581 | ixz="0.003217" | Configuration field | Sets ixz to "0.003217". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1582 | iyy="0.023323" | Configuration field | Sets iyy to "0.023323". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1583 | iyz="-0.002324" | Configuration field | Sets iyz to "-0.002324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1584 | izz="0.003711" /&gt; | Configuration field | Sets izz to "0.003711" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1585 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1586 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1587 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1588 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1589 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1590 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1591 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1592 | filename="meshes/right_hip_yaw_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_hip_yaw_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1593 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1594 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1595 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1596 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1597 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1598 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1599 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1600 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1601 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1602 | xyz="-0.025 0.013 -0.205" | Configuration field | Sets xyz to "-0.025 0.013 -0.205". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1603 | rpy="1.5707963267948966 0 0" /&gt; | Configuration field | Sets rpy to "1.5707963267948966 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1604 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1605 | &lt;cylinder | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 1606 | radius="0.05" | Configuration field | Sets radius to "0.05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1607 | length="0.11" /&gt; | Configuration field | Sets length to "0.11" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1608 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1609 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1610 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1611 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1612 | name="right_hip_yaw_joint" | Configuration field | Sets name to "right_hip_yaw_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1613 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1614 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1615 | xyz="0.0052077 0 -0.069095" | Configuration field | Sets xyz to "0.0052077 0 -0.069095". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1616 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1617 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1618 | link="right_hip_roll_link" /&gt; | Configuration field | Sets link to "right_hip_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1619 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1620 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1621 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1622 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1623 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1624 | lower="-2.757620218" | Configuration field | Sets lower to "-2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1625 | upper="2.757620218" | Configuration field | Sets upper to "2.757620218". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1626 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1627 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1628 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1629 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1630 | name="right_knee_pitch_link"&gt; | Configuration field | Sets name to "right_knee_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1631 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1632 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1633 | xyz="0.026976 -0.001486 -0.136575" | Configuration field | Sets xyz to "0.026976 -0.001486 -0.136575". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1634 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1635 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1636 | value="2.7266" /&gt; | Configuration field | Sets value to "2.7266" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1637 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1638 | ixx="0.016508" | Configuration field | Sets ixx to "0.016508". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1639 | ixy="0.000114" | Configuration field | Sets ixy to "0.000114". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1640 | ixz="-0.001286" | Configuration field | Sets ixz to "-0.001286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1641 | iyy="0.016697" | Configuration field | Sets iyy to "0.016697". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1642 | iyz="-0.000509" | Configuration field | Sets iyz to "-0.000509". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1643 | izz="0.002297" /&gt; | Configuration field | Sets izz to "0.002297" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1644 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1645 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1646 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1647 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1648 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1649 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1650 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1651 | filename="meshes/right_knee_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_knee_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1652 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1653 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1654 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1655 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1656 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1657 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1658 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1659 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1660 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1661 | xyz="0.026 0.0 -0.17" | Configuration field | Sets xyz to "0.026 0.0 -0.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1662 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1663 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1664 | &lt;box | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 1665 | size="0.105 0.09 0.17" /&gt; | Configuration field | Sets size to "0.105 0.09 0.17" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1666 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1667 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1668 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1669 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1670 | name="right_knee_pitch_joint" | Configuration field | Sets name to "right_knee_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1671 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1672 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1673 | xyz="-0.0283 0 -0.20868" | Configuration field | Sets xyz to "-0.0283 0 -0.20868". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1674 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1675 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1676 | link="right_hip_yaw_link" /&gt; | Configuration field | Sets link to "right_hip_yaw_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1677 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1678 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1679 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1680 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1681 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1682 | lower="0.0" | Configuration field | Sets lower to "0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1683 | upper="2.583087293" | Configuration field | Sets upper to "2.583087293". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1684 | effort="135" | Configuration field | Sets effort to "135". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1685 | velocity="20.94395102" /&gt; | Configuration field | Sets velocity to "20.94395102" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1686 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1687 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1688 | name="right_ankle_pitch_link"&gt; | Configuration field | Sets name to "right_ankle_pitch_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1689 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1690 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1691 | xyz="-0.000276 0.000000 -0.003164" | Configuration field | Sets xyz to "-0.000276 0.000000 -0.003164". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1692 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1693 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1694 | value="0.1274" /&gt; | Configuration field | Sets value to "0.1274" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1695 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1696 | ixx="0.000019" | Configuration field | Sets ixx to "0.000019". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1697 | ixy="0.000000" | Configuration field | Sets ixy to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1698 | ixz="0.000000" | Configuration field | Sets ixz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1699 | iyy="0.000018" | Configuration field | Sets iyy to "0.000018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1700 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1701 | izz="0.000027" /&gt; | Configuration field | Sets izz to "0.000027" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1702 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1703 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1704 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1705 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1706 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1707 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1708 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1709 | filename="meshes/right_ankle_pitch_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_pitch_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1710 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1711 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1712 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1713 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1714 | rgba="0.847 0.847 0.847 1" /&gt; | Configuration field | Sets rgba to "0.847 0.847 0.847 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1715 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1716 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1717 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1718 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1719 | name="right_ankle_pitch_joint" | Configuration field | Sets name to "right_ankle_pitch_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1720 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1721 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1722 | xyz="0.029576 0 -0.33515" | Configuration field | Sets xyz to "0.029576 0 -0.33515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1723 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1724 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1725 | link="right_knee_pitch_link" /&gt; | Configuration field | Sets link to "right_knee_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1726 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1727 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1728 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1729 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1730 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1731 | lower="-0.837758041" | Configuration field | Sets lower to "-0.837758041". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1732 | upper="0.575958653" | Configuration field | Sets upper to "0.575958653". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1733 | effort="132" | Configuration field | Sets effort to "132". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1734 | velocity="16.63996909" /&gt; | Configuration field | Sets velocity to "16.63996909" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1735 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1736 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1737 | name="right_ankle_roll_link"&gt; | Configuration field | Sets name to "right_ankle_roll_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1738 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1739 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1740 | xyz="0.028351 0.000058 -0.012984" | Configuration field | Sets xyz to "0.028351 0.000058 -0.012984". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1741 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1742 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1743 | value="0.5237" /&gt; | Configuration field | Sets value to "0.5237" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1744 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1745 | ixx="0.000274" | Configuration field | Sets ixx to "0.000274". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1746 | ixy="0.000002" | Configuration field | Sets ixy to "0.000002". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1747 | ixz="-0.000088" | Configuration field | Sets ixz to "-0.000088". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1748 | iyy="0.001677" | Configuration field | Sets iyy to "0.001677". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1749 | iyz="0.000000" | Configuration field | Sets iyz to "0.000000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1750 | izz="0.001766" /&gt; | Configuration field | Sets izz to "0.001766" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1751 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1752 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1753 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1754 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1755 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1756 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1757 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1758 | filename="meshes/right_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1759 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1760 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1761 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1762 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1763 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1764 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1765 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1766 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1767 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1768 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1769 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1770 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1771 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1772 | filename="meshes/right_ankle_roll_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_ankle_roll_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1773 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1774 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1775 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1776 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1777 | name="right_ankle_roll_joint" | Configuration field | Sets name to "right_ankle_roll_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1778 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1779 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1780 | xyz="0 0 -0.008" | Configuration field | Sets xyz to "0 0 -0.008". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1781 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1782 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1783 | link="right_ankle_pitch_link" /&gt; | Configuration field | Sets link to "right_ankle_pitch_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1784 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1785 | link="right_ankle_roll_link" /&gt; | Configuration field | Sets link to "right_ankle_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1786 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1787 | xyz="1 0 0" /&gt; | Configuration field | Sets xyz to "1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1788 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1789 | lower="-0.314159265" | Configuration field | Sets lower to "-0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1790 | upper="0.314159265" | Configuration field | Sets upper to "0.314159265". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1791 | effort="72" | Configuration field | Sets effort to "72". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1792 | velocity="23.77138441" /&gt; | Configuration field | Sets velocity to "23.77138441" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1793 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1794 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1795 | name="logo"&gt; | Configuration field | Sets name to "logo"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1796 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1797 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1798 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1799 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1800 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1801 | value="0.001" /&gt; | Configuration field | Sets value to "0.001" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1802 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1803 | ixx="0.000001" | Configuration field | Sets ixx to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1804 | ixy="0.00000" | Configuration field | Sets ixy to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1805 | ixz="0.00000" | Configuration field | Sets ixz to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1806 | iyy="0.000001" | Configuration field | Sets iyy to "0.000001". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1807 | iyz="0.00000" | Configuration field | Sets iyz to "0.00000". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1808 | izz="0.000001" /&gt; | Configuration field | Sets izz to "0.000001" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1809 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1810 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1811 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1812 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1813 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1814 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1815 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1816 | filename="meshes/logo.STL" /&gt; | Configuration field | Sets filename to "meshes/logo.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1817 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1818 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1819 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1820 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1821 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1822 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1823 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1824 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1825 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1826 | name="logo" | Configuration field | Sets name to "logo". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1827 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1828 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1829 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1830 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1831 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1832 | link="trunk" /&gt; | Configuration field | Sets link to "trunk" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1833 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1834 | link="logo" /&gt; | Configuration field | Sets link to "logo" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1835 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1836 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1837 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1838 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1839 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1840 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1841 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1842 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1843 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1844 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1845 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1846 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1847 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1848 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1849 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1850 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1851 | name="left_palm_link"&gt; | Configuration field | Sets name to "left_palm_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1852 | &lt;inertial&gt;&lt;origin xyz="-0.0029787944008666 -0.000452551657325986 0.036654705440297" rpy="0 0 0"/&gt;&lt;mass value="0.16914"/&gt;&lt;inertia ixx="0.00014" ixy="2.54e-06" ixz="6.91e-06" iyy="9.47e-05" iyz="-6.63e-06" izz="6e-05"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1853 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1854 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1855 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1856 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1857 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1858 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1859 | filename="meshes/left_palm_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_palm_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1860 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1861 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1862 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1863 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1864 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1865 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1866 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1867 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1868 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1869 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1870 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1871 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1872 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1873 | filename="meshes/left_palm_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_palm_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1874 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1875 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1876 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1877 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1878 | name="left_palm_joint" | Configuration field | Sets name to "left_palm_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1879 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1880 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1881 | xyz="0 0.0735 0" | Configuration field | Sets xyz to "0 0.0735 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1882 | rpy="-1.5708 1.5708 0" /&gt; | Configuration field | Sets rpy to "-1.5708 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1883 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1884 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1885 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1886 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1887 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1888 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1889 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1890 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1891 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1892 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1893 | name="left_finger1_link1"&gt; | Configuration field | Sets name to "left_finger1_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1894 | &lt;inertial&gt;&lt;origin xyz="-0.00312584337053766 0.00124334711478157 -0.00755622685821667" rpy="0 0 0"/&gt;&lt;mass value="0.0075"/&gt;&lt;inertia ixx="3.2e-07" ixy="-2e-08" ixz="0.0" iyy="3e-07" iyz="4e-08" izz="2.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1895 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1896 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1897 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1898 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1899 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1900 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1901 | filename="meshes/left_finger1_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1902 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1903 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1904 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1905 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1906 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1907 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1908 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1909 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1910 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1911 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1912 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1913 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1914 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1915 | filename="meshes/left_finger1_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1916 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1917 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1918 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1919 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1920 | name="left_finger1_joint1" | Configuration field | Sets name to "left_finger1_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1921 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1922 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1923 | xyz="0.00843985365597852 -0.0205866432293554 0.0288928344107784" | Configuration field | Sets xyz to "0.00843985365597852 -0.0205866432293554 0.0288928344107784". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1924 | rpy="1.5023139401368 0.43577167910554 3.11264835810693" /&gt; | Configuration field | Sets rpy to "1.5023139401368 0.43577167910554 3.11264835810693" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1925 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1926 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1927 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1928 | link="left_finger1_link1" /&gt; | Configuration field | Sets link to "left_finger1_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1929 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1930 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1931 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1932 | lower="0.0475" | Configuration field | Sets lower to "0.0475". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1933 | upper="1.6033" | Configuration field | Sets upper to "1.6033". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1934 | effort="0.4452" | Configuration field | Sets effort to "0.4452". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1935 | velocity="8.587" /&gt; | Configuration field | Sets velocity to "8.587" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1936 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1937 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1938 | name="left_finger1_link2"&gt; | Configuration field | Sets name to "left_finger1_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1939 | &lt;inertial&gt;&lt;origin xyz="-0.00142783471547994 1.46615421709184e-05 -0.0156342507741224" rpy="0 0 0"/&gt;&lt;mass value="0.0248"/&gt;&lt;inertia ixx="2.76e-06" ixy="2e-08" ixz="1e-08" iyy="2.81e-06" iyz="2e-08" izz="6.8e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1940 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1941 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1942 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1943 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1944 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1945 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1946 | filename="meshes/left_finger1_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1947 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1948 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1949 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1950 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1951 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1952 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1953 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1954 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1955 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1956 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1957 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1958 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1959 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1960 | filename="meshes/left_finger1_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1961 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1962 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1963 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1964 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1965 | name="left_finger1_joint2" | Configuration field | Sets name to "left_finger1_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1966 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1967 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1968 | xyz="-0.0054483 0.0058191 -0.01388" | Configuration field | Sets xyz to "-0.0054483 0.0058191 -0.01388". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1969 | rpy="0.14937 -0.34623 1.5901" /&gt; | Configuration field | Sets rpy to "0.14937 -0.34623 1.5901" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1970 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1971 | link="left_finger1_link1" /&gt; | Configuration field | Sets link to "left_finger1_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1972 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1973 | link="left_finger1_link2" /&gt; | Configuration field | Sets link to "left_finger1_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1974 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1975 | xyz="0 -1 0" /&gt; | Configuration field | Sets xyz to "0 -1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1976 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1977 | lower="-0.1387" | Configuration field | Sets lower to "-0.1387". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1978 | upper="0.9324" | Configuration field | Sets upper to "0.9324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1979 | effort="0.4259" | Configuration field | Sets effort to "0.4259". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1980 | velocity="11.1" /&gt; | Configuration field | Sets velocity to "11.1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1981 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1982 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1983 | name="left_finger1_link3"&gt; | Configuration field | Sets name to "left_finger1_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1984 | &lt;inertial&gt;&lt;origin xyz="0.00112319665690949 1.57299540108416e-05 -0.0130565799894585" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.46e-06" ixy="0.0" ixz="-2e-08" iyy="1.42e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1985 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1986 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1987 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1988 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1989 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1990 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1991 | filename="meshes/left_finger1_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1992 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1993 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1994 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1995 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1996 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1997 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1998 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1999 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2000 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2001 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2002 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2003 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2004 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2005 | filename="meshes/left_finger1_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2006 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2007 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2008 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2009 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2010 | name="left_finger1_joint3" | Configuration field | Sets name to "left_finger1_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2011 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2012 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2013 | xyz="-0.000846961087777298 0.000991504133990267 -0.0346562987377679" | Configuration field | Sets xyz to "-0.000846961087777298 0.000991504133990267 -0.0346562987377679". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2014 | rpy="0.0332538563601251 0.0117623260174173 -1.90877003040037" /&gt; | Configuration field | Sets rpy to "0.0332538563601251 0.0117623260174173 -1.90877003040037" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2015 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2016 | link="left_finger1_link2" /&gt; | Configuration field | Sets link to "left_finger1_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2017 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2018 | link="left_finger1_link3" /&gt; | Configuration field | Sets link to "left_finger1_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2019 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2020 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2021 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2022 | lower="-0.4642" | Configuration field | Sets lower to "-0.4642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2023 | upper="1.5623" | Configuration field | Sets upper to "1.5623". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2024 | effort="0.1888" | Configuration field | Sets effort to "0.1888". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2025 | velocity="13.578" /&gt; | Configuration field | Sets velocity to "13.578" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2026 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2027 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2028 | name="left_finger1_link4"&gt; | Configuration field | Sets name to "left_finger1_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2029 | &lt;inertial&gt;&lt;origin xyz="0.00119215114836296 1.41428709807684e-05 -0.00821130287749315" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.18e-06" ixy="0.0" ixz="1.2e-07" iyy="1.25e-06" iyz="0.0" izz="5.1e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2030 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2031 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2032 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2033 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2034 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2035 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2036 | filename="meshes/left_finger1_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2037 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2038 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2039 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2040 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2041 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2042 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2043 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2044 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2045 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2046 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2047 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2048 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2049 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2050 | filename="meshes/left_finger1_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2051 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2052 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2053 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2054 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2055 | name="left_finger1_joint4" | Configuration field | Sets name to "left_finger1_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2056 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2057 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2058 | xyz="0 0 -0.0294999998969489" | Configuration field | Sets xyz to "0 0 -0.0294999998969489". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2059 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2060 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2061 | link="left_finger1_link3" /&gt; | Configuration field | Sets link to "left_finger1_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2062 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2063 | link="left_finger1_link4" /&gt; | Configuration field | Sets link to "left_finger1_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2064 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2065 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2066 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2067 | lower="-0.4699" | Configuration field | Sets lower to "-0.4699". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2068 | upper="1.5568" | Configuration field | Sets upper to "1.5568". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2069 | effort="0.1468" | Configuration field | Sets effort to "0.1468". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2070 | velocity="12.863" /&gt; | Configuration field | Sets velocity to "12.863" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2071 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2072 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2073 | name="left_finger1_tip_link"&gt; | Configuration field | Sets name to "left_finger1_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2074 | &lt;inertial&gt;&lt;origin xyz="-0.000321120906836544 5.07425935932157e-05 0.000622110779642859" rpy="0 0 0"/&gt;&lt;mass value="0.0041"/&gt;&lt;inertia ixx="5.5e-07" ixy="0.0" ixz="2e-08" iyy="5.2e-07" iyz="0.0" izz="2.7e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2075 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2076 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2077 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2078 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2079 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2080 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2081 | filename="meshes/left_finger1_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2082 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2083 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2084 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2085 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2086 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2087 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2088 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2089 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2090 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2091 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2092 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2093 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2094 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2095 | filename="meshes/left_finger1_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger1_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2096 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2097 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2098 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2099 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2100 | name="left_finger1_tip_fixed" | Configuration field | Sets name to "left_finger1_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2101 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2102 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2103 | xyz="0.00104999999999626 0 -0.0235000000000007" | Configuration field | Sets xyz to "0.00104999999999626 0 -0.0235000000000007". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2104 | rpy="3.14159265358971 0 -3.14159265358979" /&gt; | Configuration field | Sets rpy to "3.14159265358971 0 -3.14159265358979" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2105 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2106 | link="left_finger1_link4" /&gt; | Configuration field | Sets link to "left_finger1_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2107 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2108 | link="left_finger1_tip_link" /&gt; | Configuration field | Sets link to "left_finger1_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2109 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2110 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2111 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2112 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2113 | name="left_finger2_link1"&gt; | Configuration field | Sets name to "left_finger2_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2114 | &lt;inertial&gt;&lt;origin xyz="-0.00134243892861889 -5.65576364214282e-09 0.000258175161295587" rpy="0 0 0"/&gt;&lt;mass value="0.0032"/&gt;&lt;inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2115 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2116 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2117 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2118 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2119 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2120 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2121 | filename="meshes/left_finger2_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2122 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2123 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2124 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2125 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2126 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2127 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2128 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2129 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2130 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2131 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2132 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2133 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2134 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2135 | filename="meshes/left_finger2_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2136 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2137 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2138 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2139 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2140 | name="left_finger2_joint1" | Configuration field | Sets name to "left_finger2_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2141 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2142 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2143 | xyz="-0.00587008921400943 -0.0294338632807759 0.0919165306703557" | Configuration field | Sets xyz to "-0.00587008921400943 -0.0294338632807759 0.0919165306703557". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2144 | rpy="0.110463316505378 -0.0251937198594477 0.223332069867641" /&gt; | Configuration field | Sets rpy to "0.110463316505378 -0.0251937198594477 0.223332069867641" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2145 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2146 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2147 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2148 | link="left_finger2_link1" /&gt; | Configuration field | Sets link to "left_finger2_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2149 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2150 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2151 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2152 | lower="-0.1585" | Configuration field | Sets lower to "-0.1585". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2153 | upper="1.5604" | Configuration field | Sets upper to "1.5604". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2154 | effort="0.6188" | Configuration field | Sets effort to "0.6188". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2155 | velocity="8.203" /&gt; | Configuration field | Sets velocity to "8.203" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2156 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2157 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2158 | name="left_finger2_link2"&gt; | Configuration field | Sets name to "left_finger2_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2159 | &lt;inertial&gt;&lt;origin xyz="-0.00453252206258244 4.38298002711224e-07 0.0209110403187525" rpy="0 0 0"/&gt;&lt;mass value="0.033"/&gt;&lt;inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2160 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2161 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2162 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2163 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2164 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2165 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2166 | filename="meshes/left_finger2_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2167 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2168 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2169 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2170 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2171 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2172 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2173 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2174 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2175 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2176 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2177 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2178 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2179 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2180 | filename="meshes/left_finger2_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2181 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2182 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2183 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2184 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2185 | name="left_finger2_joint2" | Configuration field | Sets name to "left_finger2_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2186 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2187 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2188 | xyz="0.000389540189408399 0 0.00402230398376657" | Configuration field | Sets xyz to "0.000389540189408399 0 0.00402230398376657". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2189 | rpy="0 -0.0462278050739338 0" /&gt; | Configuration field | Sets rpy to "0 -0.0462278050739338 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2190 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2191 | link="left_finger2_link1" /&gt; | Configuration field | Sets link to "left_finger2_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2192 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2193 | link="left_finger2_link2" /&gt; | Configuration field | Sets link to "left_finger2_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2194 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2195 | xyz="-1 0 0" /&gt; | Configuration field | Sets xyz to "-1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2196 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2197 | lower="-0.37" | Configuration field | Sets lower to "-0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2198 | upper="0.37" | Configuration field | Sets upper to "0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2199 | effort="0.1822" | Configuration field | Sets effort to "0.1822". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2200 | velocity="8.115" /&gt; | Configuration field | Sets velocity to "8.115" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2201 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2202 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2203 | name="left_finger2_link3"&gt; | Configuration field | Sets name to "left_finger2_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2204 | &lt;inertial&gt;&lt;origin xyz="-0.00112187305056449 -6.72383091306211e-05 0.0157188385130449" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2205 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2206 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2207 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2208 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2209 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2210 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2211 | filename="meshes/left_finger2_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2212 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2213 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2214 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2215 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2216 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2217 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2218 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2219 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2220 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2221 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2222 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2223 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2224 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2225 | filename="meshes/left_finger2_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2226 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2227 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2228 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2229 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2230 | name="left_finger2_joint3" | Configuration field | Sets name to "left_finger2_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2231 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2232 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2233 | xyz="-0.00312502624735005 0.000100282455430194 0.0436176874512652" | Configuration field | Sets xyz to "-0.00312502624735005 0.000100282455430194 0.0436176874512652". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2234 | rpy="0 0 0.000268612717770449" /&gt; | Configuration field | Sets rpy to "0 0 0.000268612717770449" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2235 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2236 | link="left_finger2_link2" /&gt; | Configuration field | Sets link to "left_finger2_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2237 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2238 | link="left_finger2_link3" /&gt; | Configuration field | Sets link to "left_finger2_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2239 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2240 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2241 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2242 | lower="-0.4777" | Configuration field | Sets lower to "-0.4777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2243 | upper="1.5485" | Configuration field | Sets upper to "1.5485". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2244 | effort="0.2251" | Configuration field | Sets effort to "0.2251". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2245 | velocity="13.578" /&gt; | Configuration field | Sets velocity to "13.578" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2246 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2247 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2248 | name="left_finger2_link4"&gt; | Configuration field | Sets name to "left_finger2_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2249 | &lt;inertial&gt;&lt;origin xyz="-0.000894378084124292 -8.29346633020867e-05 0.00535175866484416" rpy="0 0 0"/&gt;&lt;mass value="0.014"/&gt;&lt;inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2250 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2251 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2252 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2253 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2254 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2255 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2256 | filename="meshes/left_finger2_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2257 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2258 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2259 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2260 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2261 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2262 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2263 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2264 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2265 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2266 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2267 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2268 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2269 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2270 | filename="meshes/left_finger2_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2271 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2272 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2273 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2274 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2275 | name="left_finger2_joint4" | Configuration field | Sets name to "left_finger2_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2276 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2277 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2278 | xyz="0 0 0.0294999999999921" | Configuration field | Sets xyz to "0 0 0.0294999999999921". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2279 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2280 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2281 | link="left_finger2_link3" /&gt; | Configuration field | Sets link to "left_finger2_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2282 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2283 | link="left_finger2_link4" /&gt; | Configuration field | Sets link to "left_finger2_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2284 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2285 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2286 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2287 | lower="-0.4683" | Configuration field | Sets lower to "-0.4683". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2288 | upper="1.5753" | Configuration field | Sets upper to "1.5753". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2289 | effort="0.2170" | Configuration field | Sets effort to "0.2170". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2290 | velocity="12.863" /&gt; | Configuration field | Sets velocity to "12.863" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2291 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2292 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2293 | name="left_finger2_tip_link"&gt; | Configuration field | Sets name to "left_finger2_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2294 | &lt;inertial&gt;&lt;origin xyz="0.000717599084723131 -8.44809051070428e-06 -0.00585768176210114" rpy="0 0 0"/&gt;&lt;mass value="0.00318"/&gt;&lt;inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2295 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2296 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2297 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2298 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2299 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2300 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2301 | filename="meshes/left_finger2_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2302 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2303 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2304 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2305 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2306 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2307 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2308 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2309 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2310 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2311 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2312 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2313 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2314 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2315 | filename="meshes/left_finger2_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger2_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2316 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2317 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2318 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2319 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2320 | name="left_finger2_tip_fixed" | Configuration field | Sets name to "left_finger2_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2321 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2322 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2323 | xyz="-0.00199999998882132 -9.99999775618474E-05 0.0239466139626726" | Configuration field | Sets xyz to "-0.00199999998882132 -9.99999775618474E-05 0.0239466139626726". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2324 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2325 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2326 | link="left_finger2_link4" /&gt; | Configuration field | Sets link to "left_finger2_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2327 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2328 | link="left_finger2_tip_link" /&gt; | Configuration field | Sets link to "left_finger2_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2329 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2330 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2331 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2332 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2333 | name="left_finger3_link1"&gt; | Configuration field | Sets name to "left_finger3_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2334 | &lt;inertial&gt;&lt;origin xyz="-0.00135189648465354 -1.49581419299494e-08 0.000202846484209235" rpy="0 0 0"/&gt;&lt;mass value="0.0032"/&gt;&lt;inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2335 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2336 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2337 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2338 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2339 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2340 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2341 | filename="meshes/left_finger3_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2342 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2343 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2344 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2345 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2346 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2347 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2348 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2349 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2350 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2351 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2352 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2353 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2354 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2355 | filename="meshes/left_finger3_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2356 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2357 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2358 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2359 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2360 | name="left_finger3_joint1" | Configuration field | Sets name to "left_finger3_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2361 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2362 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2363 | xyz="-0.01046 -0.0074615 0.089544" | Configuration field | Sets xyz to "-0.01046 -0.0074615 0.089544". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2364 | rpy="5.0693E-05 0 -0.00057944" /&gt; | Configuration field | Sets rpy to "5.0693E-05 0 -0.00057944" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2365 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2366 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2367 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2368 | link="left_finger3_link1" /&gt; | Configuration field | Sets link to "left_finger3_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2369 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2370 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2371 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2372 | lower="-0.1644" | Configuration field | Sets lower to "-0.1644". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2373 | upper="1.5516" | Configuration field | Sets upper to "1.5516". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2374 | effort="0.6494" | Configuration field | Sets effort to "0.6494". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2375 | velocity="8.203" /&gt; | Configuration field | Sets velocity to "8.203" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2376 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2377 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2378 | name="left_finger3_link2"&gt; | Configuration field | Sets name to "left_finger3_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2379 | &lt;inertial&gt;&lt;origin xyz="-0.00633780329162388 3.07421349281852e-06 0.0204364275125137" rpy="0 0 0"/&gt;&lt;mass value="0.033"/&gt;&lt;inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2380 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2381 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2382 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2383 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2384 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2385 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2386 | filename="meshes/left_finger3_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2387 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2388 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2389 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2390 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2391 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2392 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2393 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2394 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2395 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2396 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2397 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2398 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2399 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2400 | filename="meshes/left_finger3_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2401 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2402 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2403 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2404 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2405 | name="left_finger3_joint2" | Configuration field | Sets name to "left_finger3_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2406 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2407 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2408 | xyz="0.000224188923157675 0 0.00403489896760838" | Configuration field | Sets xyz to "0.000224188923157675 0 0.00403489896760838". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2409 | rpy="0 -0.0872664630099629 0" /&gt; | Configuration field | Sets rpy to "0 -0.0872664630099629 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2410 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2411 | link="left_finger3_link1" /&gt; | Configuration field | Sets link to "left_finger3_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2412 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2413 | link="left_finger3_link2" /&gt; | Configuration field | Sets link to "left_finger3_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2414 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2415 | xyz="-1 0 0" /&gt; | Configuration field | Sets xyz to "-1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2416 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2417 | lower="-0.37" | Configuration field | Sets lower to "-0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2418 | upper="0.37" | Configuration field | Sets upper to "0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2419 | effort="0.1827" | Configuration field | Sets effort to "0.1827". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2420 | velocity="8.115" /&gt; | Configuration field | Sets velocity to "8.115" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2421 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2422 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2423 | name="left_finger3_link3"&gt; | Configuration field | Sets name to "left_finger3_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2424 | &lt;inertial&gt;&lt;origin xyz="-0.00112187206031908 -6.72195699478878e-05 0.0157188383883545" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2425 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2426 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2427 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2428 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2429 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2430 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2431 | filename="meshes/left_finger3_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2432 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2433 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2434 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2435 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2436 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2437 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2438 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2439 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2440 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2441 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2442 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2443 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2444 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2445 | filename="meshes/left_finger3_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2446 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2447 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2448 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2449 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2450 | name="left_finger3_joint3" | Configuration field | Sets name to "left_finger3_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2451 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2452 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2453 | xyz="-0.00312502618421547 0.000100282625113788 0.0436176874508615" | Configuration field | Sets xyz to "-0.00312502618421547 0.000100282625113788 0.0436176874508615". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2454 | rpy="0 0 0.000268612717747223" /&gt; | Configuration field | Sets rpy to "0 0 0.000268612717747223" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2455 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2456 | link="left_finger3_link2" /&gt; | Configuration field | Sets link to "left_finger3_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2457 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2458 | link="left_finger3_link3" /&gt; | Configuration field | Sets link to "left_finger3_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2459 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2460 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2461 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2462 | lower="-0.4739" | Configuration field | Sets lower to "-0.4739". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2463 | upper="1.5512" | Configuration field | Sets upper to "1.5512". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2464 | effort="0.2078" | Configuration field | Sets effort to "0.2078". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2465 | velocity="13.578" /&gt; | Configuration field | Sets velocity to "13.578" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2466 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2467 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2468 | name="left_finger3_link4"&gt; | Configuration field | Sets name to "left_finger3_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2469 | &lt;inertial&gt;&lt;origin xyz="-0.000894360550804676 -8.29500264891304e-05 0.00535176646607979" rpy="0 0 0"/&gt;&lt;mass value="0.014"/&gt;&lt;inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2470 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2471 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2472 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2473 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2474 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2475 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2476 | filename="meshes/left_finger3_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2477 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2478 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2479 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2480 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2481 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2482 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2483 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2484 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2485 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2486 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2487 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2488 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2489 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2490 | filename="meshes/left_finger3_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2491 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2492 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2493 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2494 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2495 | name="left_finger3_joint4" | Configuration field | Sets name to "left_finger3_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2496 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2497 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2498 | xyz="0 0 0.0294999999999998" | Configuration field | Sets xyz to "0 0 0.0294999999999998". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2499 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2500 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2501 | link="left_finger3_link3" /&gt; | Configuration field | Sets link to "left_finger3_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2502 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2503 | link="left_finger3_link4" /&gt; | Configuration field | Sets link to "left_finger3_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2504 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2505 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2506 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2507 | lower="-0.4684" | Configuration field | Sets lower to "-0.4684". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2508 | upper="1.5745" | Configuration field | Sets upper to "1.5745". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2509 | effort="0.2018" | Configuration field | Sets effort to "0.2018". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2510 | velocity="12.863" /&gt; | Configuration field | Sets velocity to "12.863" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2511 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2512 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2513 | name="left_finger3_tip_link"&gt; | Configuration field | Sets name to "left_finger3_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2514 | &lt;inertial&gt;&lt;origin xyz="0.000762258859382664 -7.6173785743764e-07 -0.00585762976136608" rpy="0 0 0"/&gt;&lt;mass value="0.00318"/&gt;&lt;inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2515 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2516 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2517 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2518 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2519 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2520 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2521 | filename="meshes/left_finger3_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2522 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2523 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2524 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2525 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2526 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2527 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2528 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2529 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2530 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2531 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2532 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2533 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2534 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2535 | filename="meshes/left_finger3_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger3_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2536 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2537 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2538 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2539 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2540 | name="left_finger3_tip_fixed" | Configuration field | Sets name to "left_finger3_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2541 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2542 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2543 | xyz="-0.00199999998882053 -9.99999999926624E-05 0.0239466139625789" | Configuration field | Sets xyz to "-0.00199999998882053 -9.99999999926624E-05 0.0239466139625789". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2544 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2545 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2546 | link="left_finger3_link4" /&gt; | Configuration field | Sets link to "left_finger3_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2547 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2548 | link="left_finger3_tip_link" /&gt; | Configuration field | Sets link to "left_finger3_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2549 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2550 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2551 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2552 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2553 | name="left_finger4_link1"&gt; | Configuration field | Sets name to "left_finger4_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2554 | &lt;inertial&gt;&lt;origin xyz="-0.00135118675339803 -9.65326286614387e-09 0.000207528544014832" rpy="0 0 0"/&gt;&lt;mass value="0.0032"/&gt;&lt;inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2555 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2556 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2557 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2558 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2559 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2560 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2561 | filename="meshes/left_finger4_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2562 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2563 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2564 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2565 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2566 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2567 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2568 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2569 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2570 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2571 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2572 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2573 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2574 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2575 | filename="meshes/left_finger4_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2576 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2577 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2578 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2579 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2580 | name="left_finger4_joint1" | Configuration field | Sets name to "left_finger4_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2581 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2582 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2583 | xyz="-0.0076649 0.013712 0.084429" | Configuration field | Sets xyz to "-0.0076649 0.013712 0.084429". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2584 | rpy="-0.090059 0 -0.054679" /&gt; | Configuration field | Sets rpy to "-0.090059 0 -0.054679" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2585 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2586 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2587 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2588 | link="left_finger4_link1" /&gt; | Configuration field | Sets link to "left_finger4_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2589 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2590 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2591 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2592 | lower="-0.1554" | Configuration field | Sets lower to "-0.1554". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2593 | upper="1.5585" | Configuration field | Sets upper to "1.5585". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2594 | effort="0.6389" | Configuration field | Sets effort to "0.6389". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2595 | velocity="8.203" /&gt; | Configuration field | Sets velocity to "8.203" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2596 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2597 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2598 | name="left_finger4_link2"&gt; | Configuration field | Sets name to "left_finger4_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2599 | &lt;inertial&gt;&lt;origin xyz="-0.00452747286008461 0.0002141653801618 0.0209110368688094" rpy="0 0 0"/&gt;&lt;mass value="0.033"/&gt;&lt;inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2600 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2601 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2602 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2603 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2604 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2605 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2606 | filename="meshes/left_finger4_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2607 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2608 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2609 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2610 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2611 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2612 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2613 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2614 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2615 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2616 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2617 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2618 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2619 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2620 | filename="meshes/left_finger4_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2621 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2622 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2623 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2624 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2625 | name="left_finger4_joint2" | Configuration field | Sets name to "left_finger4_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2626 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2627 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2628 | xyz="0.000238272023819444 0 0.00403409169489746" | Configuration field | Sets xyz to "0.000238272023819444 0 0.00403409169489746". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2629 | rpy="0 -0.0837758044893524 0" /&gt; | Configuration field | Sets rpy to "0 -0.0837758044893524 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2630 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2631 | link="left_finger4_link1" /&gt; | Configuration field | Sets link to "left_finger4_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2632 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2633 | link="left_finger4_link2" /&gt; | Configuration field | Sets link to "left_finger4_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2634 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2635 | xyz="-1 0 0" /&gt; | Configuration field | Sets xyz to "-1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2636 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2637 | lower="-0.37" | Configuration field | Sets lower to "-0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2638 | upper="0.37" | Configuration field | Sets upper to "0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2639 | effort="0.1832" | Configuration field | Sets effort to "0.1832". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2640 | velocity="8.115" /&gt; | Configuration field | Sets velocity to "8.115" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2641 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2642 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2643 | name="left_finger4_link3"&gt; | Configuration field | Sets name to "left_finger4_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2644 | &lt;inertial&gt;&lt;origin xyz="-0.00112187686014802 -6.72060755895765e-05 0.015718842473584" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2645 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2646 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2647 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2648 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2649 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2650 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2651 | filename="meshes/left_finger4_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2652 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2653 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2654 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2655 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2656 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2657 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2658 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2659 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2660 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2661 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2662 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2663 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2664 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2665 | filename="meshes/left_finger4_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2666 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2667 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2668 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2669 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2670 | name="left_finger4_joint3" | Configuration field | Sets name to "left_finger4_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2671 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2672 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2673 | xyz="-0.00312502629370909 0.000100282441161618 0.0436176874512648" | Configuration field | Sets xyz to "-0.00312502629370909 0.000100282441161618 0.0436176874512648". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2674 | rpy="0 0 0.000268623287696204" /&gt; | Configuration field | Sets rpy to "0 0 0.000268623287696204" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2675 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2676 | link="left_finger4_link2" /&gt; | Configuration field | Sets link to "left_finger4_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2677 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2678 | link="left_finger4_link3" /&gt; | Configuration field | Sets link to "left_finger4_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2679 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2680 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2681 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2682 | lower="-0.4765" | Configuration field | Sets lower to "-0.4765". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2683 | upper="1.5487" | Configuration field | Sets upper to "1.5487". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2684 | effort="0.2249" | Configuration field | Sets effort to "0.2249". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2685 | velocity="13.578" /&gt; | Configuration field | Sets velocity to "13.578" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2686 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2687 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2688 | name="left_finger4_link4"&gt; | Configuration field | Sets name to "left_finger4_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2689 | &lt;inertial&gt;&lt;origin xyz="-0.000894364002322151 -8.29585181423027e-05 0.00535176963985756" rpy="0 0 0"/&gt;&lt;mass value="0.014"/&gt;&lt;inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2690 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2691 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2692 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2693 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2694 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2695 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2696 | filename="meshes/left_finger4_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2697 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2698 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2699 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2700 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2701 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2702 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2703 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2704 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2705 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2706 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2707 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2708 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2709 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2710 | filename="meshes/left_finger4_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2711 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2712 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2713 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2714 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2715 | name="left_finger4_joint4" | Configuration field | Sets name to "left_finger4_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2716 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2717 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2718 | xyz="0 0 0.0295000000000005" | Configuration field | Sets xyz to "0 0 0.0295000000000005". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2719 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2720 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2721 | link="left_finger4_link3" /&gt; | Configuration field | Sets link to "left_finger4_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2722 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2723 | link="left_finger4_link4" /&gt; | Configuration field | Sets link to "left_finger4_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2724 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2725 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2726 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2727 | lower="-0.4777" | Configuration field | Sets lower to "-0.4777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2728 | upper="1.5634" | Configuration field | Sets upper to "1.5634". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2729 | effort="0.2044" | Configuration field | Sets effort to "0.2044". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2730 | velocity="12.863" /&gt; | Configuration field | Sets velocity to "12.863" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2731 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2732 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2733 | name="left_finger4_tip_link"&gt; | Configuration field | Sets name to "left_finger4_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2734 | &lt;inertial&gt;&lt;origin xyz="0.00076005480047972 -1.77864189068594e-05 -0.00585759702543506" rpy="0 0 0"/&gt;&lt;mass value="0.00318"/&gt;&lt;inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2735 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2736 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2737 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2738 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2739 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2740 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2741 | filename="meshes/left_finger4_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2742 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2743 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2744 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2745 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2746 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2747 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2748 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2749 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2750 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2751 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2752 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2753 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2754 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2755 | filename="meshes/left_finger4_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger4_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2756 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2757 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2758 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2759 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2760 | name="left_finger4_tip_fixed" | Configuration field | Sets name to "left_finger4_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2761 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2762 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2763 | xyz="-0.00199999999999928 -9.99999794204474E-05 0.0239466139617312" | Configuration field | Sets xyz to "-0.00199999999999928 -9.99999794204474E-05 0.0239466139617312". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2764 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2765 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2766 | link="left_finger4_link4" /&gt; | Configuration field | Sets link to "left_finger4_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2767 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2768 | link="left_finger4_tip_link" /&gt; | Configuration field | Sets link to "left_finger4_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2769 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2770 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2771 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2772 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2773 | name="left_finger5_link1"&gt; | Configuration field | Sets name to "left_finger5_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2774 | &lt;inertial&gt;&lt;origin xyz="-0.00135329447496806 -2.35789230987327e-08 0.000193346570700414" rpy="0 0 0"/&gt;&lt;mass value="0.0032"/&gt;&lt;inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2775 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2776 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2777 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2778 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2779 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2780 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2781 | filename="meshes/left_finger5_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2782 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2783 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2784 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2785 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2786 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2787 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2788 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2789 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2790 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2791 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2792 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2793 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2794 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2795 | filename="meshes/left_finger5_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2796 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2797 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2798 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2799 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2800 | name="left_finger5_joint1" | Configuration field | Sets name to "left_finger5_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2801 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2802 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2803 | xyz="-0.00226865105948153 0.0340011106647822 0.0742813381432918" | Configuration field | Sets xyz to "-0.00226865105948153 0.0340011106647822 0.0742813381432918". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2804 | rpy="-0.191650218499317 0 -0.175676455157885" /&gt; | Configuration field | Sets rpy to "-0.191650218499317 0 -0.175676455157885" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2805 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2806 | link="left_palm_link" /&gt; | Configuration field | Sets link to "left_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2807 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2808 | link="left_finger5_link1" /&gt; | Configuration field | Sets link to "left_finger5_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2809 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2810 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2811 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2812 | lower="-0.1626" | Configuration field | Sets lower to "-0.1626". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2813 | upper="1.5585" | Configuration field | Sets upper to "1.5585". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2814 | effort="0.6441" | Configuration field | Sets effort to "0.6441". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2815 | velocity="8.203" /&gt; | Configuration field | Sets velocity to "8.203" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2816 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2817 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2818 | name="left_finger5_link2"&gt; | Configuration field | Sets name to "left_finger5_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2819 | &lt;inertial&gt;&lt;origin xyz="-0.00453252784898839 4.36745136160599e-07 0.0209110443867004" rpy="0 0 0"/&gt;&lt;mass value="0.033"/&gt;&lt;inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2820 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2821 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2822 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2823 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2824 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2825 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2826 | filename="meshes/left_finger5_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2827 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2828 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2829 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2830 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2831 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2832 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2833 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2834 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2835 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2836 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2837 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2838 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2839 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2840 | filename="meshes/left_finger5_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2841 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2842 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2843 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2844 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2845 | name="left_finger5_joint2" | Configuration field | Sets name to "left_finger5_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2846 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2847 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2848 | xyz="0.000196015009673409 0 0.00403636545307588" | Configuration field | Sets xyz to "0.000196015009673409 0 0.00403636545307588". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2849 | rpy="0 -0.0942477800158131 0" /&gt; | Configuration field | Sets rpy to "0 -0.0942477800158131 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2850 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2851 | link="left_finger5_link1" /&gt; | Configuration field | Sets link to "left_finger5_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2852 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2853 | link="left_finger5_link2" /&gt; | Configuration field | Sets link to "left_finger5_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2854 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2855 | xyz="-1 0 0" /&gt; | Configuration field | Sets xyz to "-1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2856 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2857 | lower="-0.37" | Configuration field | Sets lower to "-0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2858 | upper="0.37" | Configuration field | Sets upper to "0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2859 | effort="0.1798" | Configuration field | Sets effort to "0.1798". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2860 | velocity="8.115" /&gt; | Configuration field | Sets velocity to "8.115" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2861 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2862 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2863 | name="left_finger5_link3"&gt; | Configuration field | Sets name to "left_finger5_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2864 | &lt;inertial&gt;&lt;origin xyz="-0.00112187608632448 -6.71933271821773e-05 0.0157188470383108" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2865 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2866 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2867 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2868 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2869 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2870 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2871 | filename="meshes/left_finger5_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2872 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2873 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2874 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2875 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2876 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2877 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2878 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2879 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2880 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2881 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2882 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2883 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2884 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2885 | filename="meshes/left_finger5_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2886 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2887 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2888 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2889 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2890 | name="left_finger5_joint3" | Configuration field | Sets name to "left_finger5_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2891 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2892 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2893 | xyz="-0.00312502637316564 0.000100282626826854 0.0436176864544762" | Configuration field | Sets xyz to "-0.00312502637316564 0.000100282626826854 0.0436176864544762". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2894 | rpy="0 0 0.000268612717748753" /&gt; | Configuration field | Sets rpy to "0 0 0.000268612717748753" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2895 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2896 | link="left_finger5_link2" /&gt; | Configuration field | Sets link to "left_finger5_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2897 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2898 | link="left_finger5_link3" /&gt; | Configuration field | Sets link to "left_finger5_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2899 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2900 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2901 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2902 | lower="-0.4768" | Configuration field | Sets lower to "-0.4768". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2903 | upper="1.5490" | Configuration field | Sets upper to "1.5490". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2904 | effort="0.2384" | Configuration field | Sets effort to "0.2384". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2905 | velocity="13.578" /&gt; | Configuration field | Sets velocity to "13.578" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2906 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2907 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2908 | name="left_finger5_link4"&gt; | Configuration field | Sets name to "left_finger5_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2909 | &lt;inertial&gt;&lt;origin xyz="-0.000894376068463737 -8.29587184504807e-05 0.00535176561210726" rpy="0 0 0"/&gt;&lt;mass value="0.014"/&gt;&lt;inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2910 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2911 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2912 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2913 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2914 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2915 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2916 | filename="meshes/left_finger5_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2917 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2918 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2919 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2920 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2921 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2922 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2923 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2924 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2925 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2926 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2927 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2928 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2929 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2930 | filename="meshes/left_finger5_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2931 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2932 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2933 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2934 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2935 | name="left_finger5_joint4" | Configuration field | Sets name to "left_finger5_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2936 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2937 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2938 | xyz="0 0 0.0295000009963936" | Configuration field | Sets xyz to "0 0 0.0295000009963936". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2939 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2940 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2941 | link="left_finger5_link3" /&gt; | Configuration field | Sets link to "left_finger5_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2942 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2943 | link="left_finger5_link4" /&gt; | Configuration field | Sets link to "left_finger5_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2944 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2945 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2946 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2947 | lower="-0.4683" | Configuration field | Sets lower to "-0.4683". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2948 | upper="1.5735" | Configuration field | Sets upper to "1.5735". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2949 | effort="0.1866" | Configuration field | Sets effort to "0.1866". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2950 | velocity="12.863" /&gt; | Configuration field | Sets velocity to "12.863" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2951 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2952 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2953 | name="left_finger5_tip_link"&gt; | Configuration field | Sets name to "left_finger5_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2954 | &lt;inertial&gt;&lt;origin xyz="0.000743020095030855 4.15556515511589e-06 -0.00585759127452531" rpy="0 0 0"/&gt;&lt;mass value="0.00318"/&gt;&lt;inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2955 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2956 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2957 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2958 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2959 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2960 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2961 | filename="meshes/left_finger5_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2962 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2963 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2964 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2965 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2966 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2967 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2968 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2969 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2970 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2971 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2972 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2973 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2974 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2975 | filename="meshes/left_finger5_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_finger5_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2976 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2977 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2978 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2979 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2980 | name="left_finger5_tip_fixed" | Configuration field | Sets name to "left_finger5_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2981 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2982 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2983 | xyz="-0.00200000001120192 -9.99999794204162E-05 0.0239466139607956" | Configuration field | Sets xyz to "-0.00200000001120192 -9.99999794204162E-05 0.0239466139607956". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2984 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2985 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2986 | link="left_finger5_link4" /&gt; | Configuration field | Sets link to "left_finger5_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2987 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2988 | link="left_finger5_tip_link" /&gt; | Configuration field | Sets link to "left_finger5_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2989 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2990 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2991 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2992 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2993 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2994 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2995 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2996 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2997 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2998 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2999 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3000 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3001 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3002 | name="right_palm_link"&gt; | Configuration field | Sets name to "right_palm_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3003 | &lt;inertial&gt;&lt;origin xyz="-0.0029795 0.00045572 0.036654" rpy="0 0 0"/&gt;&lt;mass value="0.16914"/&gt;&lt;inertia ixx="0.00014" ixy="2.54e-06" ixz="6.91e-06" iyy="9.47e-05" iyz="-6.63e-06" izz="6e-05"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3004 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3005 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3006 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3007 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3008 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3009 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3010 | filename="meshes/right_palm_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_palm_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3011 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3012 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3013 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3014 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3015 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3016 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3017 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3018 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3019 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3020 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3021 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3022 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3023 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3024 | filename="meshes/right_palm_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_palm_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3025 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3026 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3027 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3028 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3029 | name="right_palm_joint" | Configuration field | Sets name to "right_palm_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3030 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3031 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3032 | xyz="0 -0.0735 0" | Configuration field | Sets xyz to "0 -0.0735 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3033 | rpy="1.5708 1.5708 0" /&gt; | Configuration field | Sets rpy to "1.5708 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3034 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3035 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3036 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3037 | link="right_palm_link" /&gt; | Configuration field | Sets link to "right_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3038 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3039 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3040 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3041 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3042 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3043 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3044 | name="right_finger1_link1"&gt; | Configuration field | Sets name to "right_finger1_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3045 | &lt;inertial&gt;&lt;origin xyz="-0.0024628 -0.0014428 0.0077802" rpy="0 0 0"/&gt;&lt;mass value="0.0075"/&gt;&lt;inertia ixx="3.2e-07" ixy="-2e-08" ixz="0.0" iyy="3e-07" iyz="4e-08" izz="2.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3046 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3047 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3048 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3049 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3050 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3051 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3052 | filename="meshes/right_finger1_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3053 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3054 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3055 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3056 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3057 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3058 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3059 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3060 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3061 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3062 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3063 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3064 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3065 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3066 | filename="meshes/right_finger1_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3067 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3068 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3069 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3070 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3071 | name="right_finger1_joint1" | Configuration field | Sets name to "right_finger1_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3072 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3073 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3074 | xyz="0.0085244 0.020575 0.028712" | Configuration field | Sets xyz to "0.0085244 0.020575 0.028712". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3075 | rpy="-1.328 -0.37161 -0.7307" /&gt; | Configuration field | Sets rpy to "-1.328 -0.37161 -0.7307" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3076 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3077 | link="right_palm_link" /&gt; | Configuration field | Sets link to "right_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3078 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3079 | link="right_finger1_link1" /&gt; | Configuration field | Sets link to "right_finger1_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3080 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3081 | xyz="-0 1 -0" /&gt; | Configuration field | Sets xyz to "-0 1 -0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3082 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3083 | lower="0.0475" | Configuration field | Sets lower to "0.0475". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3084 | upper="1.6033" | Configuration field | Sets upper to "1.6033". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3085 | effort="0.4452" | Configuration field | Sets effort to "0.4452". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3086 | velocity="8.58701992" /&gt; | Configuration field | Sets velocity to "8.58701992" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3087 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3088 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3089 | name="right_finger1_link2"&gt; | Configuration field | Sets name to "right_finger1_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3090 | &lt;inertial&gt;&lt;origin xyz="0.0011196 -1.2405e-05 0.015663" rpy="0 0 0"/&gt;&lt;mass value="0.0248"/&gt;&lt;inertia ixx="2.76e-06" ixy="2e-08" ixz="1e-08" iyy="2.81e-06" iyz="2e-08" izz="6.8e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3091 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3092 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3093 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3094 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3095 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3096 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3097 | filename="meshes/right_finger1_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3098 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3099 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3100 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3101 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3102 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3103 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3104 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3105 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3106 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3107 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3108 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3109 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3110 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3111 | filename="meshes/right_finger1_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3112 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3113 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3114 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3115 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3116 | name="right_finger1_joint2" | Configuration field | Sets name to "right_finger1_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3117 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3118 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3119 | xyz="-0.0047549 -0.0060191 0.014132" | Configuration field | Sets xyz to "-0.0047549 -0.0060191 0.014132". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3120 | rpy="-0.57428 -0.23677 1.8034" /&gt; | Configuration field | Sets rpy to "-0.57428 -0.23677 1.8034" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3121 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3122 | link="right_finger1_link1" /&gt; | Configuration field | Sets link to "right_finger1_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3123 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3124 | link="right_finger1_link2" /&gt; | Configuration field | Sets link to "right_finger1_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3125 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3126 | xyz="-0 -1 -0" /&gt; | Configuration field | Sets xyz to "-0 -1 -0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3127 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3128 | lower="-0.1387" | Configuration field | Sets lower to "-0.1387". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3129 | upper="0.9324" | Configuration field | Sets upper to "0.9324". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3130 | effort="0.4259" | Configuration field | Sets effort to "0.4259". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3131 | velocity="11.10029404" /&gt; | Configuration field | Sets velocity to "11.10029404" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3132 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3133 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3134 | name="right_finger1_link3"&gt; | Configuration field | Sets name to "right_finger1_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3135 | &lt;inertial&gt;&lt;origin xyz="-0.0011235 -1.579e-05 0.013056" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.46e-06" ixy="0.0" ixz="-2e-08" iyy="1.42e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3136 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3137 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3138 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3139 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3140 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3141 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3142 | filename="meshes/right_finger1_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3143 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3144 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3145 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3146 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3147 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3148 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3149 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3150 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3151 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3152 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3153 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3154 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3155 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3156 | filename="meshes/right_finger1_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3157 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3158 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3159 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3160 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3161 | name="right_finger1_joint3" | Configuration field | Sets name to "right_finger1_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3162 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3163 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3164 | xyz="0.00018873 -0.0009916 0.034664" | Configuration field | Sets xyz to "0.00018873 -0.0009916 0.034664". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3165 | rpy="0.049049 0.017311 -1.9085" /&gt; | Configuration field | Sets rpy to "0.049049 0.017311 -1.9085" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3166 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3167 | link="right_finger1_link2" /&gt; | Configuration field | Sets link to "right_finger1_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3168 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3169 | link="right_finger1_link3" /&gt; | Configuration field | Sets link to "right_finger1_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3170 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3171 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3172 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3173 | lower="-0.4642" | Configuration field | Sets lower to "-0.4642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3174 | upper="1.5623" | Configuration field | Sets upper to "1.5623". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3175 | effort="0.1888" | Configuration field | Sets effort to "0.1888". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3176 | velocity="12.86307659" /&gt; | Configuration field | Sets velocity to "12.86307659" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3177 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3178 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3179 | name="right_finger1_link4"&gt; | Configuration field | Sets name to "right_finger1_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3180 | &lt;inertial&gt;&lt;origin xyz="-0.0011922 0.00023589 0.0082118" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.18e-06" ixy="0.0" ixz="1.2e-07" iyy="1.25e-06" iyz="0.0" izz="5.1e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3181 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3182 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3183 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3184 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3185 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3186 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3187 | filename="meshes/right_finger1_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3188 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3189 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3190 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3191 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3192 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3193 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3194 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3195 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3196 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3197 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3198 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3199 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3200 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3201 | filename="meshes/right_finger1_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3202 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3203 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3204 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3205 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3206 | name="right_finger1_joint4" | Configuration field | Sets name to "right_finger1_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3207 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3208 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3209 | xyz="0 -0.00025 0.0295" | Configuration field | Sets xyz to "0 -0.00025 0.0295". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3210 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3211 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3212 | link="right_finger1_link3" /&gt; | Configuration field | Sets link to "right_finger1_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3213 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3214 | link="right_finger1_link4" /&gt; | Configuration field | Sets link to "right_finger1_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3215 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3216 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3217 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3218 | lower="-0.4699" | Configuration field | Sets lower to "-0.4699". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3219 | upper="1.5568" | Configuration field | Sets upper to "1.5568". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3220 | effort="0.1468" | Configuration field | Sets effort to "0.1468". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3221 | velocity="13.57866158" /&gt; | Configuration field | Sets velocity to "13.57866158" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3222 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3223 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3224 | name="right_finger1_tip_link"&gt; | Configuration field | Sets name to "right_finger1_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3225 | &lt;inertial&gt;&lt;origin xyz="-0.00018237 -3.9481e-06 -0.0041777" rpy="0 0 0"/&gt;&lt;mass value="0.0041"/&gt;&lt;inertia ixx="5.5e-07" ixy="0.0" ixz="2e-08" iyy="5.2e-07" iyz="0.0" izz="2.7e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3226 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3227 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3228 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3229 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3230 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3231 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3232 | filename="meshes/right_finger1_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3233 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3234 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3235 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3236 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3237 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3238 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3239 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3240 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3241 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3242 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3243 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3244 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3245 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3246 | filename="meshes/right_finger1_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger1_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3247 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3248 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3249 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3250 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3251 | name="right_finger1_tip_fixed" | Configuration field | Sets name to "right_finger1_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3252 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3253 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3254 | xyz="-0.0011048 0.00023218 0.0283" | Configuration field | Sets xyz to "-0.0011048 0.00023218 0.0283". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3255 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3256 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3257 | link="right_finger1_link4" /&gt; | Configuration field | Sets link to "right_finger1_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3258 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3259 | link="right_finger1_tip_link" /&gt; | Configuration field | Sets link to "right_finger1_tip_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3260 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3261 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3262 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3263 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3264 | name="right_finger2_link1"&gt; | Configuration field | Sets name to "right_finger2_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3265 | &lt;inertial&gt;&lt;origin xyz="-0.0013291 -3.2911e-08 0.00031987" rpy="0 0 0"/&gt;&lt;mass value="0.0032"/&gt;&lt;inertia ixx="8e-08" ixy="0.0" ixz="-3e-08" iyy="7e-08" iyz="0.0" izz="8e-08"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3266 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3267 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3268 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3269 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3270 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3271 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3272 | filename="meshes/right_finger2_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3273 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3274 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3275 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3276 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3277 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3278 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3279 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3280 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3281 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3282 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3283 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3284 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3285 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3286 | filename="meshes/right_finger2_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3287 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3288 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3289 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3290 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3291 | name="right_finger2_joint1" | Configuration field | Sets name to "right_finger2_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3292 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3293 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3294 | xyz="-0.0058701 0.029434 0.091917" | Configuration field | Sets xyz to "-0.0058701 0.029434 0.091917". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3295 | rpy="-0.11071 -0.071139 -0.21822" /&gt; | Configuration field | Sets rpy to "-0.11071 -0.071139 -0.21822" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3296 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3297 | link="right_palm_link" /&gt; | Configuration field | Sets link to "right_palm_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3298 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3299 | link="right_finger2_link1" /&gt; | Configuration field | Sets link to "right_finger2_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3300 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3301 | xyz="0 1 0" /&gt; | Configuration field | Sets xyz to "0 1 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3302 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3303 | lower="-0.1585" | Configuration field | Sets lower to "-0.1585". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3304 | upper="1.5604" | Configuration field | Sets upper to "1.5604". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3305 | effort="0.6188" | Configuration field | Sets effort to "0.6188". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3306 | velocity="8.203047484" /&gt; | Configuration field | Sets velocity to "8.203047484" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3307 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3308 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3309 | name="right_finger2_link2"&gt; | Configuration field | Sets name to "right_finger2_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3310 | &lt;inertial&gt;&lt;origin xyz="-0.0061577 -4.1189e-07 0.020911" rpy="0 0 0"/&gt;&lt;mass value="0.033"/&gt;&lt;inertia ixx="6.31e-06" ixy="0.0" ixz="-1.6e-07" iyy="6.34e-06" iyz="0.0" izz="8.9e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3311 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3312 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3313 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3314 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3315 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3316 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3317 | filename="meshes/right_finger2_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3318 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3319 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3320 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3321 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3322 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3323 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3324 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3325 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3326 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3327 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3328 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3329 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3330 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3331 | filename="meshes/right_finger2_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3332 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3333 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3334 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3335 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3336 | name="right_finger2_joint2" | Configuration field | Sets name to "right_finger2_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3337 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3338 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3339 | xyz="0.0022 0 0.004" | Configuration field | Sets xyz to "0.0022 0 0.004". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3340 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3341 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3342 | link="right_finger2_link1" /&gt; | Configuration field | Sets link to "right_finger2_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3343 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3344 | link="right_finger2_link2" /&gt; | Configuration field | Sets link to "right_finger2_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3345 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3346 | xyz="-1 0 0" /&gt; | Configuration field | Sets xyz to "-1 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3347 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3348 | lower="-0.37" | Configuration field | Sets lower to "-0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3349 | upper="0.37" | Configuration field | Sets upper to "0.37". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3350 | effort="0.1822" | Configuration field | Sets effort to "0.1822". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3351 | velocity="8.115781022" /&gt; | Configuration field | Sets velocity to "8.115781022" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3352 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3353 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3354 | name="right_finger2_link3"&gt; | Configuration field | Sets name to "right_finger2_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3355 | &lt;inertial&gt;&lt;origin xyz="-0.0011668 4.1873e-06 0.026893" rpy="0 0 0"/&gt;&lt;mass value="0.0165"/&gt;&lt;inertia ixx="1.47e-06" ixy="0.0" ixz="3e-08" iyy="1.44e-06" iyz="0.0" izz="4.5e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3356 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3357 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3358 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3359 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3360 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3361 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3362 | filename="meshes/right_finger2_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3363 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3364 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3365 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3366 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3367 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3368 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3369 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3370 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3371 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3372 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3373 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3374 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3375 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3376 | filename="meshes/right_finger2_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3377 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3378 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3379 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3380 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3381 | name="right_finger2_joint3" | Configuration field | Sets name to "right_finger2_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3382 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3383 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3384 | xyz="-0.0047503 0 0.043618" | Configuration field | Sets xyz to "-0.0047503 0 0.043618". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3385 | rpy="0 0 -0.00026861" /&gt; | Configuration field | Sets rpy to "0 0 -0.00026861" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3386 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3387 | link="right_finger2_link2" /&gt; | Configuration field | Sets link to "right_finger2_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3388 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3389 | link="right_finger2_link3" /&gt; | Configuration field | Sets link to "right_finger2_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3390 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3391 | xyz="-0 1 -0" /&gt; | Configuration field | Sets xyz to "-0 1 -0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3392 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3393 | lower="-0.4777" | Configuration field | Sets lower to "-0.4777". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3394 | upper="1.5485" | Configuration field | Sets upper to "1.5485". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3395 | effort="0.2251" | Configuration field | Sets effort to "0.2251". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3396 | velocity="12.86307659" /&gt; | Configuration field | Sets velocity to "12.86307659" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3397 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3398 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3399 | name="right_finger2_link4"&gt; | Configuration field | Sets name to "right_finger2_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3400 | &lt;inertial&gt;&lt;origin xyz="-0.00089438 1.7042e-05 0.0053518" rpy="0 0 0"/&gt;&lt;mass value="0.014"/&gt;&lt;inertia ixx="9.5e-07" ixy="0.0" ixz="1.4e-07" iyy="8.6e-07" iyz="-1e-08" izz="3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3401 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3402 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3403 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3404 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3405 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3406 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3407 | filename="meshes/right_finger2_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3408 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3409 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3410 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3411 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3412 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3413 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3414 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3415 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3416 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3417 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3418 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3419 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3420 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3421 | filename="meshes/right_finger2_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3422 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3423 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3424 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3425 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3426 | name="right_finger2_joint4" | Configuration field | Sets name to "right_finger2_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3427 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3428 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3429 | xyz="0 0 0.0295" | Configuration field | Sets xyz to "0 0 0.0295". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3430 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3431 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3432 | link="right_finger2_link3" /&gt; | Configuration field | Sets link to "right_finger2_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3433 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3434 | link="right_finger2_link4" /&gt; | Configuration field | Sets link to "right_finger2_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3435 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3436 | xyz="-0 1 -0" /&gt; | Configuration field | Sets xyz to "-0 1 -0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3437 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3438 | lower="-0.4683" | Configuration field | Sets lower to "-0.4683". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3439 | upper="1.5753" | Configuration field | Sets upper to "1.5753". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3440 | effort="0.2170" | Configuration field | Sets effort to "0.2170". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3441 | velocity="13.57866158" /&gt; | Configuration field | Sets velocity to "13.57866158" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3442 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3443 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3444 | name="right_finger2_tip_link"&gt; | Configuration field | Sets name to "right_finger2_tip_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3445 | &lt;inertial&gt;&lt;origin xyz="-0.00020111 3.8638e-06 -0.009311" rpy="0 0 0"/&gt;&lt;mass value="0.00318"/&gt;&lt;inertia ixx="2e-07" ixy="0.0" ixz="0.0" iyy="2.1e-07" iyz="0.0" izz="1.3e-07"/&gt;&lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3446 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3447 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3448 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3449 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3450 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3451 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3452 | filename="meshes/right_finger2_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3453 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3454 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3455 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3456 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3457 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3458 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3459 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3460 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3461 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3462 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3463 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3464 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3465 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3466 | filename="meshes/right_finger2_tip_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_finger2_tip_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3467 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3468 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3469 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3470 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3471 | name="right_finger2_tip_fixed" | Configuration field | Sets name to "right_finger2_tip_fixed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3472 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
