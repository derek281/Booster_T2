# Source atlas · Part 30

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_029.md) · [Next part](part_031.md)

<a id="f-f1d242f100d8d8"></a>

#### 10.222 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_Revo2Hand/T2_31dof_Revo2Hand.urdf

- Package and format — · xml · mode depends on caller. 2981 lines.
- Role T2 31dof Revo2Hand — Robot descriptions, meshes and simulation assets.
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
 1844  <link name="left_base_link">
 1845      <inertial>
 1846        <origin xyz="-0.00526250771717109 0.00339255905687133 0.0521379173026012" rpy="0 0 0" />
 1847        <mass value="0.238" />
 1848        <inertia ixx="2.10902217235295E-05" ixy="-3.91382468722039E-08" ixz="9.20954665152033E-08" iyy="1.44592446991944E-05" iyz="1.10000625250951E-06" izz="7.99782051792634E-06" />
 1849      </inertial>
 1850      <visual>
 1851        <origin xyz="0 0 0" rpy="0 0 0" />
 1852        <geometry>
 1853          <mesh filename="meshes/left_base_link.STL" />
 1854        </geometry>
 1855        <material name="">
 1856          <color rgba="0.2078 0.2078 0.2078 1" />
 1857        </material>
 1858      </visual>
 1859   <visual>
 1860        <origin xyz="0 0 0" rpy="0 0 0" />
 1861        <geometry>
 1862          <mesh filename="meshes/left_base_visual_link.STL" />
 1863        </geometry>
 1864        <material name="">
 1865          <color rgba="0.2078 0.2078 0.2078 1" />
 1866        </material>
 1867      </visual>
 1868      <collision>
 1869        <origin xyz="0 0 0" rpy="0 0 0" />
 1870        <geometry>
 1871          <mesh filename="meshes/left_base_link.STL" />
 1872        </geometry>
 1873      </collision>
 1874    </link>
 1875  <joint
 1876      name="left_base_joint"
 1877      type="fixed">
 1878      <origin
 1879        xyz="0 0.07 0"
 1880        rpy="-1.5708 1.5708 0" />
 1881      <parent
 1882        link="left_wrist_roll_link" />
 1883      <child
 1884        link="left_base_link" />
 1885      <axis
 1886        xyz="0 0 0" />
 1887    </joint>
 1888  
 1889    <link name="left_thumb_metacarpal_link">
 1890      <inertial>
 1891        <origin xyz="1.52303696287076E-05 -0.00707240283482268 -0.00420839832903629" rpy="0 0 0" />
 1892        <mass value="0.01" />
 1893        <inertia ixx="1.59238866130872E-07" ixy="4.69114607598503E-09" ixz="4.93233725002151E-10" iyy="1.60911967461756E-07" iyz="1.48144948560702E-08" izz="5.13544258620214E-08" />
 1894      </inertial>
 1895      <visual>
 1896        <origin xyz="0 0 0" rpy="0 0 0" />
 1897        <geometry>
 1898          <mesh filename="meshes/left_thumb_metacarpal_link.STL" />
 1899        </geometry>
 1900        <material name="">
 1901          <color rgba="0.2078 0.2078 0.2078 1" />
 1902        </material>
 1903      </visual>
 1904      <collision>
 1905        <origin xyz="0 0 0" rpy="0 0 0" />
 1906        <geometry>
 1907          <mesh filename="meshes/left_thumb_metacarpal_link.STL" />
 1908        </geometry>
 1909      </collision>
 1910    </link>
 1911    <joint name="left_thumb_metacarpal_joint" type="revolute">
 1912      <origin xyz="0.0045 -0.019 0.027825" rpy="0 0 0.16787" />
 1913      <parent link="left_base_link" />
 1914      <child link="left_thumb_metacarpal_link" />
 1915      <axis xyz="0 0 1" />
 1916      <limit lower="0" upper="1.57" effort="0.5" velocity="2.6175" />
 1917    </joint>
 1918    <link name="left_thumb_proximal_link">
 1919      <inertial>
 1920        <origin xyz="-3.69149416382109E-07 -0.0277015790929176 -0.00202668257181579" rpy="0 0 0" />
 1921        <mass value="0.05" />
 1922        <inertia ixx="2.40450829263392E-06" ixy="1.70278763843824E-10" ixz="1.21632944893438E-11" iyy="5.12299191364743E-07" iyz="2.89023502749285E-08" izz="2.56255682995404E-06" />
 1923      </inertial>
 1924      <visual>
 1925        <origin xyz="0 0 0" rpy="0 0 0" />
 1926        <geometry>
 1927          <mesh filename="meshes/left_thumb_proximal_link.STL" />
 1928        </geometry>
 1929        <material name="">
 1930          <color rgba="0.2078 0.2078 0.2078 1" />
 1931        </material>
 1932      </visual>
 1933   <visual>
 1934        <origin xyz="0 0 0" rpy="0 0 0" />
 1935        <geometry>
 1936          <mesh filename="meshes/left_thumb_proximal_visual_link.STL" />
 1937        </geometry>
 1938        <material name="">
 1939          <color rgba="0.2078 0.2078 0.2078 1" />
 1940        </material>
 1941      </visual>
 1942      <collision>
 1943        <origin xyz="0 0 0" rpy="0 0 0" />
 1944        <geometry>
 1945          <mesh filename="meshes/left_thumb_proximal_link.STL" />
 1946        </geometry>
 1947      </collision>
 1948    </link>
 1949    <joint name="left_thumb_proximal_joint" type="revolute">
 1950      <origin xyz="0 -0.014227 0" rpy="-0.17488 0.23736 -0.16787" />
 1951      <parent link="left_thumb_metacarpal_link" />
 1952      <child link="left_thumb_proximal_link" />
 1953      <axis xyz="-1 0 0" />
 1954      <limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" />
 1955    </joint>
 1956    <link name="left_thumb_distal_link">
 1957      <inertial>
 1958        <origin xyz="1.65618684180163E-07 -0.0117550891981016 1.1366609064185E-05" rpy="0 0 0" />
 1959        <mass value="0.01" />
 1960        <inertia ixx="1.6780928553031E-07" ixy="1.91856562375217E-11" ixz="2.69475202672276E-12" iyy="1.15357239984326E-07" iyz="-1.25182560702847E-08" izz="2.1956615213811E-07" />
 1961      </inertial>
 1962      <visual>
 1963        <origin xyz="0 0 0" rpy="0 0 0" />
 1964        <geometry>
 1965          <mesh filename="meshes/left_thumb_distal_link.STL" />
 1966        </geometry>
 1967        <material name="">
 1968          <color rgba="0.2078 0.2078 0.2078 1" />
 1969        </material>
 1970      </visual>
 1971      <collision>
 1972        <origin xyz="0 0 0" rpy="0 0 0" />
 1973        <geometry>
 1974          <mesh filename="meshes/left_thumb_distal_link.STL" />
 1975        </geometry>
 1976      </collision>
 1977    </link>
 1978    <joint name="left_thumb_distal_joint" type="revolute">
 1979      <origin xyz="0 -0.052 0" rpy="0 0 0" />
 1980      <parent link="left_thumb_proximal_link" />
 1981      <child link="left_thumb_distal_link" />
 1982      <axis xyz="-1 0 0" />
 1983      <limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" />
 1984      <mimic joint="left_thumb_proximal_joint" multiplier="1" offset="0" />
 1985    </joint>
 1986    <link name="left_thumb_tip_link">
 1987      </link>
 1988    <joint name="left_thumb_tip_joint" type="fixed">
 1989      <origin xyz="0 -0.026529 -0.0017734" rpy="0.06675 0 0" />
 1990      <parent link="left_thumb_distal_link" />
 1991      <child link="left_thumb_tip_link" />
 1992      <axis xyz="0 0 0" />
 1993      </joint>
 1994    <link name="left_thumb_touch_link">
 1995      <inertial>
 1996        <origin xyz="1.3569875392111E-07 0.000717207158422314 -0.00790252458933401" rpy="0 0 0" />
 1997        <mass value="0.002" />
 1998        <inertia ixx="1.67809287404785E-07" ixy="1.93619566820214E-11" ixz="-6.84472317111877E-13" iyy="1.14222234138764E-07" iyz="6.09432087624352E-09" izz="2.20701159969439E-07" />
 1999      </inertial>
 2000      <visual>
 2001        <origin xyz="0 0 0" rpy="0 0 0" />
 2002        <geometry>
 2003          <mesh filename="meshes/left_thumb_touch_link.STL" />
 2004        </geometry>
 2005        <material name="">
 2006          <color rgba="0.2078 0.2078 0.2078 1" />
 2007        </material>
 2008      </visual>
 2009      <collision>
 2010        <origin xyz="0 0 0" rpy="0 0 0" />
 2011        <geometry>
 2012          <mesh filename="meshes/left_thumb_touch_link.STL" />
 2013        </geometry>
 2014      </collision>
 2015    </link>
 2016    <joint name="left_thumb_touch_joint" type="fixed">
 2017      <origin xyz="0 -0.013836 0.0076686" rpy="0.17488 0 0" />
 2018      <parent link="left_thumb_distal_link" />
 2019      <child link="left_thumb_touch_link" />
 2020      <axis xyz="0 0 0" />
 2021    </joint>
 2022    <link name="left_index_proximal_link">
 2023      <inertial>
 2024        <origin xyz="-0.002235387426012 -3.80544615179342E-06 0.0176439423080373" rpy="0 0 0" />
 2025        <mass value="0.009" />
 2026        <inertia ixx="2.51863526940901E-07" ixy="-3.10934654014342E-11" ixz="-6.36901300651623E-09" iyy="2.36343210839019E-07" iyz="-1.71663811116803E-10" izz="9.30397543724724E-08" />
 2027      </inertial>
 2028      <visual>
 2029        <origin xyz="0 0 0" rpy="0 0 0" />
 2030        <geometry>
 2031          <mesh filename="meshes/left_index_proximal_link.STL" />
 2032        </geometry>
 2033        <material name="">
 2034          <color rgba="0.2078 0.2078 0.2078 1" />
 2035        </material>
 2036      </visual>
 2037      <collision>
 2038        <origin xyz="0 0 0" rpy="0 0 0" />
 2039        <geometry>
 2040          <mesh filename="meshes/left_index_proximal_link.STL" />
 2041        </geometry>
 2042      </collision>
 2043    </link>
 2044    <joint name="left_index_proximal_joint" type="revolute">
 2045      <origin xyz="-0.0021349 -0.029578 0.080876" rpy="0.11819 0.14743 0.17422" />
 2046      <parent link="left_base_link" />
 2047      <child link="left_index_proximal_link" />
 2048      <axis xyz="0 1 0" />
 2049      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2050    </joint>
 2051    <link name="left_index_distal_link">
 2052      <inertial>
 2053        <origin xyz="0.00330165933067644 6.31887000952791E-08 0.0142075801783598" rpy="0 0 0" />
 2054        <mass value="0.009" />
 2055        <inertia ixx="3.39958467120803E-07" ixy="-2.00727556234471E-14" ixz="-8.7500943582372E-08" iyy="3.62235423626446E-07" iyz="2.21291910181288E-12" izz="9.10339055645575E-08" />
 2056      </inertial>
 2057      <visual>
 2058        <origin xyz="0 0 0" rpy="0 0 0" />
 2059        <geometry>
 2060          <mesh filename="meshes/left_index_distal_link.STL" />
 2061        </geometry>
 2062        <material name="">
 2063          <color rgba="0.2078 0.2078 0.2078 1" />
 2064        </material>
 2065      </visual>
 2066      <collision>
 2067        <origin xyz="0 0 0" rpy="0 0 0" />
 2068        <geometry>
 2069          <mesh filename="meshes/left_index_distal_link.STL" />
 2070        </geometry>
 2071      </collision>
 2072    </link>
 2073    <joint name="left_index_distal_joint" type="revolute">
 2074      <origin xyz="0 0 0.032" rpy="0 0 0" />
 2075      <parent link="left_index_proximal_link" />
 2076      <child link="left_index_distal_link" />
 2077      <axis xyz="0 1 0" />
 2078      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2079      <mimic joint="left_index_proximal_joint" multiplier="1.155" offset="0" />
 2080    </joint>
 2081    <link name="left_index_tip_link">
 2082      </link>
 2083    <joint name="left_index_tip_joint" type="fixed">
 2084      <origin xyz="0.011097 0 0.035739" rpy="0 0.48723 0" />
 2085      <parent link="left_index_distal_link" />
 2086      <child link="left_index_tip_link" />
 2087      <axis xyz="0 0 0" />
 2088      </joint>
 2089    <link name="left_index_touch_link">
 2090      <inertial>
 2091        <origin xyz="-0.00299918181799204 7.01974568750874E-09 0.00252369841562855" rpy="0 0 0" />
 2092        <mass value="0.002" />
 2093        <inertia ixx="6.77729843516625E-09" ixy="1.88703692893536E-14" ixz="1.51511606529797E-09" iyy="5.41485427527447E-09" iyz="7.54610125535653E-13" izz="3.19157470008512E-09" />
 2094      </inertial>
 2095      <visual>
 2096        <origin xyz="0 0 0" rpy="0 0 0" />
 2097        <geometry>
 2098          <mesh filename="meshes/left_index_touch_link.STL" />
 2099        </geometry>
 2100        <material name="">
 2101          <color rgba="0.2078 0.2078 0.2078 1" />
 2102        </material>
 2103      </visual>
 2104      <collision>
 2105        <origin xyz="0 0 0" rpy="0 0 0" />
 2106        <geometry>
 2107          <mesh filename="meshes/left_index_touch_link.STL" />
 2108        </geometry>
 2109      </collision>
 2110    </link>
 2111    <joint name="left_index_touch_joint" type="fixed">
 2112      <origin xyz="0.014497 0 0.023303" rpy="0 0.4756 0" />
 2113      <parent link="left_index_distal_link" />
 2114      <child link="left_index_touch_link" />
 2115      <axis xyz="0 0 0" />
 2116    </joint>
 2117    <link name="left_middle_proximal_link">
 2118      <inertial>
 2119        <origin xyz="-0.00222419445309931 -3.61990820813788E-06 0.0203049526045434" rpy="0 0 0" />
 2120        <mass value="0.009" />
 2121        <inertia ixx="3.66885320718611E-07" ixy="-3.6430334370348E-11" ixz="-9.77995332041373E-09" iyy="3.5252138716754E-07" iyz="-2.58098211906242E-10" izz="1.12242284171831E-07" />
 2122      </inertial>
 2123      <visual>
 2124        <origin xyz="0 0 0" rpy="0 0 0" />
 2125        <geometry>
 2126          <mesh filename="meshes/left_middle_proximal_link.STL" />
 2127        </geometry>
 2128        <material name="">
 2129          <color rgba="0.2078 0.2078 0.2078 1" />
 2130        </material>
 2131      </visual>
 2132      <collision>
 2133        <origin xyz="0 0 0" rpy="0 0 0" />
 2134        <geometry>
 2135          <mesh filename="meshes/left_middle_proximal_link.STL" />
 2136        </geometry>
 2137      </collision>
 2138    </link>
 2139    <joint name="left_middle_proximal_joint" type="revolute">
 2140      <origin xyz="-0.0045935 -0.010061 0.084993" rpy="0.039468 0.1483 0.057975" />
 2141      <parent link="left_base_link" />
 2142      <child link="left_middle_proximal_link" />
 2143      <axis xyz="0 1 0" />
 2144      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2145    </joint>
 2146    <link name="left_middle_distal_link">
 2147      <inertial>
 2148        <origin xyz="0.00189418007863382 -2.26465967662765E-08 0.0168711148865022" rpy="0 0 0" />
 2149        <mass value="0.009" />
 2150        <inertia ixx="5.40534108976802E-07" ixy="2.94130244214777E-12" ixz="-8.35162930404456E-08" iyy="5.49812279010797E-07" iyz="7.84699400870312E-13" izz="9.55606707448008E-08" />
 2151      </inertial>
 2152      <visual>
 2153        <origin xyz="0 0 0" rpy="0 0 0" />
 2154        <geometry>
 2155          <mesh filename="meshes/left_middle_distal_link.STL" />
 2156        </geometry>
 2157        <material name="">
 2158          <color rgba="0.2078 0.2078 0.2078 1" />
 2159        </material>
 2160      </visual>
 2161      <collision>
 2162        <origin xyz="0 0 0" rpy="0 0 0" />
 2163        <geometry>
 2164          <mesh filename="meshes/left_middle_distal_link.STL" />
 2165        </geometry>
 2166      </collision>
 2167    </link>
 2168    <joint name="left_middle_distal_joint" type="revolute">
 2169      <origin xyz="0 0 0.037" rpy="0 0.12654 0" />
 2170      <parent link="left_middle_proximal_link" />
 2171      <child link="left_middle_distal_link" />
 2172      <axis xyz="0 1 0" />
 2173      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2174      <mimic joint="left_middle_proximal_joint" multiplier="1.155" offset="0" />
 2175    </joint>
 2176    <link name="left_middle_tip_link">
 2177      </link>
 2178    <joint name="left_middle_tip_joint" type="fixed">
 2179      <origin xyz="0.0073534 0 0.041703" rpy="0 0.34907 0" />
 2180      <parent link="left_middle_distal_link" />
 2181      <child link="left_middle_tip_link" />
 2182      <axis xyz="0 0 0" />
 2183      </joint>
 2184    <link name="left_middle_touch_link">
 2185      <inertial>
 2186        <origin xyz="-0.00319288866167638 -2.94334979245373E-08 0.00297859877777221" rpy="0 0 0" />
 2187        <mass value="0.002" />
 2188        <inertia ixx="1.00486919311226E-08" ixy="-5.43894280644511E-14" ixz="2.25918051958301E-09" iyy="8.23231100847473E-09" iyz="1.97875022250685E-13" izz="4.41272539147384E-09" />
 2189      </inertial>
 2190      <visual>
 2191        <origin xyz="0 0 0" rpy="0 0 0" />
 2192        <geometry>
 2193          <mesh filename="meshes/left_middle_touch_link.STL" />
 2194        </geometry>
 2195        <material name="">
 2196          <color rgba="0.2078 0.2078 0.2078 1" />
 2197        </material>
 2198      </visual>
 2199      <collision>
 2200        <origin xyz="0 0 0" rpy="0 0 0" />
 2201        <geometry>
 2202          <mesh filename="meshes/left_middle_touch_link.STL" />
 2203        </geometry>
 2204      </collision>
 2205    </link>
 2206    <joint name="left_middle_touch_joint" type="fixed">
 2207      <origin xyz="0.012493 0 0.028393" rpy="0 0.34907 0" />
 2208      <parent link="left_middle_distal_link" />
 2209      <child link="left_middle_touch_link" />
 2210      <axis xyz="0 0 0" />
 2211    </joint>
 2212    <link name="left_ring_proximal_link">
 2213      <inertial>
 2214        <origin xyz="-0.00234461360118865 -5.32058096490429E-06 0.0191785931520923" rpy="0 0 0" />
 2215        <mass value="0.009" />
 2216        <inertia ixx="3.14182210853629E-07" ixy="-3.44825864493725E-11" ixz="-7.78011903077364E-09" iyy="2.97623388067888E-07" iyz="-2.45023710126397E-10" izz="1.02120946203075E-07" />
 2217      </inertial>
 2218      <visual>
 2219        <origin xyz="0 0 0" rpy="0 0 0" />
 2220        <geometry>
 2221          <mesh filename="meshes/left_ring_proximal_link.STL" />
 2222        </geometry>
 2223        <material name="">
 2224          <color rgba="0.2078 0.2078 0.2078 1" />
 2225        </material>
 2226      </visual>
 2227      <collision>
 2228        <origin xyz="0 0 0" rpy="0 0 0" />
 2229        <geometry>
 2230          <mesh filename="meshes/left_ring_proximal_link.STL" />
 2231        </geometry>
 2232      </collision>
 2233    </link>
 2234    <joint name="left_ring_proximal_joint" type="revolute">
 2235      <origin xyz="-0.0046877 0.010026 0.083982" rpy="-0.039462 0.14721 -0.057932" />
 2236      <parent link="left_base_link" />
 2237      <child link="left_ring_proximal_link" />
 2238      <axis xyz="0 1 0" />
 2239      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2240    </joint>
 2241    <link name="left_ring_distal_link">
 2242      <inertial>
 2243        <origin xyz="0.00177053636256925 6.44490570182732E-08 0.0163889588075686" rpy="0 0 0" />
 2244        <mass value="0.009" />
 2245        <inertia ixx="4.97910632685663E-07" ixy="-7.13155362656436E-13" ixz="-7.8333106177264E-08" iyy="5.06076323023651E-07" iyz="-3.12724415128725E-12" izz="8.96496585961614E-08" />
 2246      </inertial>
 2247      <visual>
 2248        <origin xyz="0 0 0" rpy="0 0 0" />
 2249        <geometry>
 2250          <mesh filename="meshes/left_ring_distal_link.STL" />
 2251        </geometry>
 2252        <material name="">
 2253          <color rgba="0.2078 0.2078 0.2078 1" />
 2254        </material>
 2255      </visual>
 2256      <collision>
 2257        <origin xyz="0 0 0" rpy="0 0 0" />
 2258        <geometry>
 2259          <mesh filename="meshes/left_ring_distal_link.STL" />
 2260        </geometry>
 2261      </collision>
 2262    </link>
 2263    <joint name="left_ring_distal_joint" type="revolute">
 2264      <origin xyz="0 0 0.035" rpy="0 0.12654 0" />
 2265      <parent link="left_ring_proximal_link" />
 2266      <child link="left_ring_distal_link" />
 2267      <axis xyz="0 1 0" />
 2268      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2269      <mimic joint="left_ring_proximal_joint" multiplier="1.155" offset="0" />
 2270    </joint>
 2271    <link name="left_ring_tip_link">
 2272      </link>
 2273    <joint name="left_ring_tip_joint" type="fixed">
 2274      <origin xyz="0.0071824 0 0.040734" rpy="0 0.34907 0" />
 2275      <parent link="left_ring_distal_link" />
 2276      <child link="left_ring_tip_link" />
 2277      <axis xyz="0 0 0" />
 2278      </joint>
 2279    <link name="left_ring_touch_link">
 2280      <inertial>
 2281        <origin xyz="-0.00302345977584328 -4.05745081005771E-08 0.00304075994548066" rpy="0 0 0" />
 2282        <mass value="0.002" />
 2283        <inertia ixx="8.20180397723655E-09" ixy="-4.46948642471342E-14" ixz="1.83211397314813E-09" iyy="6.6365125312521E-09" iyz="5.98352266349244E-14" izz="3.6192579315874E-09" />
 2284      </inertial>
 2285      <visual>
 2286        <origin xyz="0 0 0" rpy="0 0 0" />
 2287        <geometry>
 2288          <mesh filename="meshes/left_ring_touch_link.STL" />
 2289        </geometry>
 2290        <material name="">
 2291          <color rgba="0.2078 0.2078 0.2078 1" />
 2292        </material>
 2293      </visual>
 2294      <collision>
 2295        <origin xyz="0 0 0" rpy="0 0 0" />
 2296        <geometry>
 2297          <mesh filename="meshes/left_ring_touch_link.STL" />
 2298        </geometry>
 2299      </collision>
 2300    </link>
 2301    <joint name="left_ring_touch_joint" type="fixed">
 2302      <origin xyz="0.012028 0 0.027796" rpy="0 0.34907 0" />
 2303      <parent link="left_ring_distal_link" />
 2304      <child link="left_ring_touch_link" />
 2305      <axis xyz="0 0 0" />
 2306    </joint>
 2307    <link name="left_pinky_proximal_link">
 2308      <inertial>
 2309        <origin xyz="-0.00213266608574047 -7.02260316783054E-06 0.0160680350593264" rpy="0 0 0" />
 2310        <mass value="0.009" />
 2311        <inertia ixx="1.97554078210582E-07" ixy="-1.34133676966674E-11" ixz="-4.58601823842206E-09" iyy="1.82022483454667E-07" iyz="-1.01838144940486E-10" izz="8.21758160050774E-08" />
 2312      </inertial>
 2313      <visual>
 2314        <origin xyz="0 0 0" rpy="0 0 0" />
 2315        <geometry>
 2316          <mesh filename="meshes/left_pinky_proximal_link.STL" />
 2317        </geometry>
 2318        <material name="">
 2319          <color rgba="0.2078 0.2078 0.2078 1" />
 2320        </material>
 2321      </visual>
 2322      <collision>
 2323        <origin xyz="0 0 0" rpy="0 0 0" />
 2324        <geometry>
 2325          <mesh filename="meshes/left_pinky_proximal_link.STL" />
 2326        </geometry>
 2327      </collision>
 2328    </link>
 2329    <joint name="left_pinky_proximal_joint" type="revolute">
 2330      <origin xyz="-0.0023733 0.029356 0.078694" rpy="-0.11815 0.14491 -0.17392" />
 2331      <parent link="left_base_link" />
 2332      <child link="left_pinky_proximal_link" />
 2333      <axis xyz="0 1 0" />
 2334      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2335    </joint>
 2336    <link name="left_pinky_distal_link">
 2337      <inertial>
 2338        <origin xyz="0.00307951040509596 -1.22880919793678E-07 0.0130238921688021" rpy="0 0 0" />
 2339        <mass value="0.009" />
 2340        <inertia ixx="2.70011721564217E-07" ixy="-3.87297641763705E-13" ixz="-6.70652466728246E-08" iyy="2.85232998853131E-07" iyz="2.31120225284722E-12" izz="7.90738051832137E-08" />
 2341      </inertial>
 2342      <visual>
 2343        <origin xyz="0 0 0" rpy="0 0 0" />
 2344        <geometry>
 2345          <mesh filename="meshes/left_pinky_distal_link.STL" />
 2346        </geometry>
 2347        <material name="">
 2348          <color rgba="0.2078 0.2078 0.2078 1" />
 2349        </material>
 2350      </visual>
 2351      <collision>
 2352        <origin xyz="0 0 0" rpy="0 0 0" />
 2353        <geometry>
 2354          <mesh filename="meshes/left_pinky_distal_link.STL" />
 2355        </geometry>
 2356      </collision>
 2357    </link>
 2358    <joint name="left_pinky_distal_joint" type="revolute">
 2359      <origin xyz="0 0 0.029" rpy="0 0 0" />
 2360      <parent link="left_pinky_proximal_link" />
 2361      <child link="left_pinky_distal_link" />
 2362      <axis xyz="0 1 0" />
 2363      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2364      <mimic joint="left_pinky_proximal_joint" multiplier="1.155" offset="0" />
 2365    </joint>
 2366    <link name="left_pinky_tip_link">
 2367      </link>
 2368    <joint name="left_pinky_tip_joint" type="fixed">
 2369      <origin xyz="0.010221 0 0.032918" rpy="0 0.4756 0" />
 2370      <parent link="left_pinky_distal_link" />
 2371      <child link="left_pinky_tip_link" />
 2372      <axis xyz="0 0 0" />
 2373      </joint>
 2374    <link name="left_pinky_touch_link">
 2375      <inertial>
 2376        <origin xyz="-0.00289141700902749 -2.11561558237372E-07 0.00165388079364141" rpy="0 0 0" />
 2377        <mass value="0.002" />
 2378        <inertia ixx="6.9191441933911E-09" ixy="1.05433982553728E-13" ixz="1.42746467369115E-09" iyy="5.34360711670272E-09" iyz="-7.73258724722553E-14" izz="3.28292125954561E-09" />
 2379      </inertial>
 2380      <visual>
 2381        <origin xyz="0 0 0" rpy="0 0 0" />
 2382        <geometry>
 2383          <mesh filename="meshes/left_pinky_touch_link.STL" />
 2384        </geometry>
 2385        <material name="">
 2386          <color rgba="0.2078 0.2078 0.2078 1" />
 2387        </material>
 2388      </visual>
 2389      <collision>
 2390        <origin xyz="0 0 0" rpy="0 0 0" />
 2391        <geometry>
 2392          <mesh filename="meshes/left_pinky_touch_link.STL" />
 2393        </geometry>
 2394      </collision>
 2395    </link>
 2396    <joint name="left_pinky_touch_joint" type="fixed">
 2397      <origin xyz="0.01401 0 0.021124" rpy="0 0.4756 0" />
 2398      <parent link="left_pinky_distal_link" />
 2399      <child link="left_pinky_touch_link" />
 2400      <axis xyz="0 0 0" />
 2401    </joint>
 2402  
 2403  
 2404  
 2405  
 2406  
 2407  
 2408  
 2409  
 2410  
 2411  <link name="right_base_link">
 2412      <inertial>
 2413        <origin xyz="-0.0052437813922142 -0.00340380255263376 0.0521266765719498" rpy="0 0 0" />
 2414        <mass value="0.238" />
 2415        <inertia ixx="2.10911666669912E-05" ixy="3.86322047662032E-08" ixz="9.36399145709391E-08" iyy="1.44621914759073E-05" iyz="-1.09576502000447E-06" izz="7.99811499549963E-06" />
 2416      </inertial>
 2417      <visual>
 2418        <origin xyz="0 0 0" rpy="0 0 0" />
 2419        <geometry>
 2420          <mesh filename="meshes/right_base_link.STL" />
 2421        </geometry>
 2422        <material name="">
 2423          <color rgba="0.2078 0.2078 0.2078 1" />
 2424        </material>
 2425      </visual>
 2426    <visual>
 2427        <origin xyz="0 0 0" rpy="0 0 0" />
 2428        <geometry>
 2429          <mesh filename="meshes/right_base_visual_link.STL" />
 2430        </geometry>
 2431        <material name="">
 2432          <color rgba="0.2078 0.2078 0.2078 1" />
 2433        </material>
 2434      </visual>
 2435      <collision>
 2436        <origin xyz="0 0 0" rpy="0 0 0" />
 2437        <geometry>
 2438          <mesh filename="meshes/right_base_link.STL" />
 2439        </geometry>
 2440      </collision>
 2441    </link>
 2442  <joint
 2443      name="right_base_joint"
 2444      type="fixed">
 2445      <origin
 2446        xyz="0 -0.07 0"
 2447        rpy="1.5708 1.5708 0" />
 2448      <parent
 2449        link="right_wrist_roll_link" />
 2450      <child
 2451        link="right_base_link" />
 2452      <axis
 2453        xyz="0 0 0" />
 2454    </joint>
 2455  
 2456    <link name="right_thumb_metacarpal_link">
 2457      <inertial>
 2458        <origin xyz="1.51105893291953E-05 0.00707242532016975 -0.00420847293427094" rpy="0 0 0" />
 2459        <mass value="0.01" />
 2460        <inertia ixx="1.59239837111329E-07" ixy="-4.69100836631313E-09" ixz="4.92933775261579E-10" iyy="1.60913456568321E-07" iyz="-1.48146725871811E-08" izz="5.13550255314669E-08" />
 2461      </inertial>
 2462      <visual>
 2463        <origin xyz="0 0 0" rpy="0 0 0" />
 2464        <geometry>
 2465          <mesh filename="meshes/right_thumb_metacarpal_link.STL" />
 2466        </geometry>
 2467        <material name="">
 2468          <color rgba="0.2078 0.2078 0.2078 1" />
 2469        </material>
 2470      </visual>
 2471      <collision>
 2472        <origin xyz="0 0 0" rpy="0 0 0" />
 2473        <geometry>
 2474          <mesh filename="meshes/right_thumb_metacarpal_link.STL" />
 2475        </geometry>
 2476      </collision>
 2477    </link>
 2478    <joint name="right_thumb_metacarpal_joint" type="revolute">
 2479      <origin xyz="0.005619 0.019867 0.027825" rpy="0 0 -0.16787" />
 2480      <parent link="right_base_link" />
 2481      <child link="right_thumb_metacarpal_link" />
 2482      <axis xyz="0 0 -1" />
 2483      <limit lower="0" upper="1.57" effort="0.5" velocity="2.6175" />
 2484    </joint>
 2485    <link name="right_thumb_proximal_link">
 2486      <inertial>
 2487        <origin xyz="-4.69719500198473E-07 0.0277015013193164 -0.00202656319478134" rpy="0 0 0" />
 2488        <mass value="0.05" />
 2489        <inertia ixx="2.40451952538979E-06" ixy="-1.31092767621418E-10" ixz="8.32477243895752E-12" iyy="5.12323837647516E-07" iyz="-2.89154745634785E-08" izz="2.56254219597565E-06" />
 2490      </inertial>
 2491      <visual>
 2492        <origin xyz="0 0 0" rpy="0 0 0" />
 2493        <geometry>
 2494          <mesh filename="meshes/right_thumb_proximal_visual_link.STL" />
 2495        </geometry>
 2496        <material name="">
 2497          <color rgba="0.2078 0.2078 0.2078 1" />
 2498        </material>
 2499      </visual>
 2500      <collision>
 2501        <origin xyz="0 0 0" rpy="0 0 0" />
 2502        <geometry>
 2503          <mesh filename="meshes/right_thumb_proximal_link.STL" />
 2504        </geometry>
 2505      </collision>
 2506    </link>
 2507    <joint name="right_thumb_proximal_joint" type="revolute">
 2508      <origin xyz="0 0.014227 0" rpy="0.17488 0.23736 0.16787" />
 2509      <parent link="right_thumb_metacarpal_link" />
 2510      <child link="right_thumb_proximal_link" />
 2511      <axis xyz="1 0 0" />
 2512      <limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" />
 2513    </joint>
 2514    <link name="right_thumb_distal_link">
 2515      <inertial>
 2516        <origin xyz="-5.88258312894663E-09 0.0117544716247141 1.13324397438934E-05" rpy="0 0 0" />
 2517        <mass value="0.01" />
 2518        <inertia ixx="1.67793545309794E-07" ixy="7.1592784782531E-12" ixz="-6.80095370887263E-12" iyy="1.15362128819332E-07" iyz="1.2517499089377E-08" izz="2.19553178338424E-07" />
 2519      </inertial>
 2520      <visual>
 2521        <origin xyz="0 0 0" rpy="0 0 0" />
 2522        <geometry>
 2523          <mesh filename="meshes/right_thumb_distal_link.STL" />
 2524        </geometry>
 2525        <material name="">
 2526          <color rgba="0.2078 0.2078 0.2078 1" />
 2527        </material>
 2528      </visual>
 2529      <collision>
 2530        <origin xyz="0 0 0" rpy="0 0 0" />
 2531        <geometry>
 2532          <mesh filename="meshes/right_thumb_distal_link.STL" />
 2533        </geometry>
 2534      </collision>
 2535    </link>
 2536    <joint name="right_thumb_distal_joint" type="revolute">
 2537      <origin xyz="0 0.052 0" rpy="0 0 0" />
 2538      <parent link="right_thumb_proximal_link" />
 2539      <child link="right_thumb_distal_link" />
 2540      <axis xyz="1 0 0" />
 2541      <limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" />
 2542      <mimic joint="right_thumb_proximal_joint" multiplier="1" offset="0" />
 2543    </joint>
 2544    <link name="right_thumb_tip_link">
 2545      </link>
 2546    <joint name="right_thumb_tip_joint" type="fixed">
 2547      <origin xyz="0 0.0265287811635831 -0.00177344281307929" rpy="-0.0667504507189062 0 0" />
 2548      <parent link="right_thumb_distal_link" />
 2549      <child link="right_thumb_tip_link" />
 2550      <axis xyz="0 0 0" />
 2551      </joint>
 2552    <link name="right_thumb_touch_link">
 2553      <inertial>
 2554        <origin xyz="-1.1806027010175E-08 -0.00152252748962305 -0.00778417824955365" rpy="0 0 0" />
 2555        <mass value="0.002" />
 2556        <inertia ixx="1.67793545299225E-07" ixy="7.5594784738105E-12" ixz="-6.38541374289843E-12" iyy="1.14159537766499E-07" iyz="5.47195888787862E-09" izz="2.20755769355424E-07" />
 2557      </inertial>
 2558      <visual>
 2559        <origin xyz="0 0 0" rpy="0 0 0" />
 2560        <geometry>
 2561          <mesh filename="meshes/right_thumb_touch_link.STL" />
 2562        </geometry>
 2563        <material name="">
 2564          <color rgba="0.2078 0.2078 0.2078 1" />
 2565        </material>
 2566      </visual>
 2567      <collision>
 2568        <origin xyz="0 0 0" rpy="0 0 0" />
 2569        <geometry>
 2570          <mesh filename="meshes/right_thumb_touch_link.STL" />
 2571        </geometry>
 2572      </collision>
 2573    </link>
 2574    <joint name="right_thumb_touch_joint" type="fixed">
 2575      <origin xyz="0 0.0137927522748974 0.00767659940411662" rpy="-0.0667504507189062 0 0" />
 2576      <parent link="right_thumb_distal_link" />
 2577      <child link="right_thumb_touch_link" />
 2578      <axis xyz="0 0 0" />
 2579    </joint>
 2580    <link name="right_index_proximal_link">
 2581      <inertial>
 2582        <origin xyz="-0.00223495193199565 3.15874577787312E-06 0.0176402020341366" rpy="0 0 0" />
 2583        <mass value="0.009" />
 2584        <inertia ixx="2.51945688372283E-07" ixy="1.19772964297278E-11" ixz="-6.37275644668917E-09" iyy="2.36435336139899E-07" iyz="1.65019165740599E-10" izz="9.30351046594029E-08" />
 2585      </inertial>
 2586      <visual>
 2587        <origin xyz="0 0 0" rpy="0 0 0" />
 2588        <geometry>
 2589          <mesh filename="meshes/right_index_proximal_link.STL" />
 2590        </geometry>
 2591        <material name="">
 2592          <color rgba="0.2078 0.2078 0.2078 1" />
 2593        </material>
 2594      </visual>
 2595      <collision>
 2596        <origin xyz="0 0 0" rpy="0 0 0" />
 2597        <geometry>
 2598          <mesh filename="meshes/right_index_proximal_link.STL" />
 2599        </geometry>
 2600      </collision>
 2601    </link>
 2602    <joint name="right_index_proximal_joint" type="revolute">
 2603      <origin xyz="-0.0021181 0.029568 0.080876" rpy="-0.11819 0.14743 -0.17422" />
 2604      <parent link="right_base_link" />
 2605      <child link="right_index_proximal_link" />
 2606      <axis xyz="0 1 0" />
 2607      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2608    </joint>
 2609    <link name="right_index_distal_link">
 2610      <inertial>
 2611        <origin xyz="0.00330169965345207 1.80502678033545E-07 0.0142076903844267" rpy="0 0 0" />
 2612        <mass value="0.009" />
 2613        <inertia ixx="3.39968050760851E-07" ixy="-2.72439842925177E-12" ixz="-8.75041192697868E-08" iyy="3.62244794159632E-07" iyz="-3.69168934117452E-12" izz="9.1034511229316E-08" />
 2614      </inertial>
 2615      <visual>
 2616        <origin xyz="0 0 0" rpy="0 0 0" />
 2617        <geometry>
 2618          <mesh filename="meshes/right_index_distal_link.STL" />
 2619        </geometry>
 2620        <material name="">
 2621          <color rgba="0.2078 0.2078 0.2078 1" />
 2622        </material>
 2623      </visual>
 2624      <collision>
 2625        <origin xyz="0 0 0" rpy="0 0 0" />
 2626        <geometry>
 2627          <mesh filename="meshes/right_index_distal_link.STL" />
 2628        </geometry>
 2629      </collision>
 2630    </link>
 2631    <joint name="right_index_distal_joint" type="revolute">
 2632      <origin xyz="0 0 0.032" rpy="0 0 0" />
 2633      <parent link="right_index_proximal_link" />
 2634      <child link="right_index_distal_link" />
 2635      <axis xyz="0 1 0" />
 2636      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2637      <mimic joint="right_index_proximal_joint" multiplier="1.155" offset="0" />
 2638    </joint>
 2639    <link name="right_index_tip_link">
 2640      </link>
 2641    <joint name="right_index_tip_joint" type="fixed">
 2642      <origin xyz="0.011097 0 0.035739" rpy="0 0.4756 0" />
 2643      <parent link="right_index_distal_link" />
 2644      <child link="right_index_tip_link" />
 2645      <axis xyz="0 0 0" />
 2646      </joint>
 2647    <link name="right_index_touch_link">
 2648      <inertial>
 2649        <origin xyz="-0.00299911641156304 0.00249742609184543 -0.000361457745670764" rpy="0 0 0" />
 2650        <mass value="0.002" />
 2651        <inertia ixx="6.77691690725075E-09" ixy="1.49925053858217E-09" ixz="-2.16894115716066E-10" iyy="3.23801290825914E-09" iyz="3.14646833837905E-10" izz="5.36791538949697E-09" />
 2652      </inertial>
 2653      <visual>
 2654        <origin xyz="0 0 0" rpy="0 0 0" />
 2655        <geometry>
 2656          <mesh filename="meshes/right_index_touch_link.STL" />
 2657        </geometry>
 2658        <material name="">
 2659          <color rgba="0.2078 0.2078 0.2078 1" />
 2660        </material>
 2661      </visual>
 2662      <collision>
 2663        <origin xyz="0 0 0" rpy="0 0 0" />
 2664        <geometry>
 2665          <mesh filename="meshes/right_index_touch_link.STL" />
 2666        </geometry>
 2667      </collision>
 2668    </link>
 2669    <joint name="right_index_touch_joint" type="fixed">
 2670      <origin xyz="0.014497 0 0.023303" rpy="1.7145 0.4756 0" />
 2671      <parent link="right_index_distal_link" />
 2672      <child link="right_index_touch_link" />
 2673      <axis xyz="0 0 0" />
 2674    </joint>
 2675    <link name="right_middle_proximal_link">
 2676      <inertial>
 2677        <origin xyz="-0.00222511101223747 5.25632286623237E-06 0.0203007776295123" rpy="0 0 0" />
 2678        <mass value="0.009" />
 2679        <inertia ixx="3.6699623719538E-07" ixy="2.68340899395639E-11" ixz="-9.79836587937102E-09" iyy="3.52645347928613E-07" iyz="2.5786558273981E-10" izz="1.12233932527467E-07" />
 2680      </inertial>
 2681      <visual>
 2682        <origin xyz="0 0 0" rpy="0 0 0" />
 2683        <geometry>
 2684          <mesh filename="meshes/right_middle_proximal_link.STL" />
 2685        </geometry>
 2686        <material name="">
 2687          <color rgba="0.2078 0.2078 0.2078 1" />
 2688        </material>
 2689      </visual>
 2690      <collision>
 2691        <origin xyz="0 0 0" rpy="0 0 0" />
 2692        <geometry>
 2693          <mesh filename="meshes/right_middle_proximal_link.STL" />
 2694        </geometry>
 2695      </collision>
 2696    </link>
 2697    <joint name="right_middle_proximal_joint" type="revolute">
 2698      <origin xyz="-0.0045767 0.010051 0.084993" rpy="-0.039468 0.1483 -0.057975" />
 2699      <parent link="right_base_link" />
 2700      <child link="right_middle_proximal_link" />
 2701      <axis xyz="0 1 0" />
 2702      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2703    </joint>
 2704    <link name="right_middle_distal_link">
 2705      <inertial>
 2706        <origin xyz="0.00400815246049972 -2.93852058033672E-08 0.0164973984498919" rpy="0 0 0" />
 2707        <mass value="0.009" />
 2708        <inertia ixx="5.12550471641205E-07" ixy="2.4957446124327E-12" ixz="-1.36569370373267E-07" iyy="5.4982769389762E-07" iyz="1.1510593712868E-12" izz="1.23560211132881E-07" />
 2709      </inertial>
 2710      <visual>
 2711        <origin xyz="0 0 0" rpy="0 0 0" />
 2712        <geometry>
 2713          <mesh filename="meshes/right_middle_distal_link.STL" />
 2714        </geometry>
 2715        <material name="">
 2716          <color rgba="0.2078 0.2078 0.2078 1" />
 2717        </material>
 2718      </visual>
 2719      <collision>
 2720        <origin xyz="0 0 0" rpy="0 0 0" />
 2721        <geometry>
 2722          <mesh filename="meshes/right_middle_distal_link.STL" />
 2723        </geometry>
 2724      </collision>
 2725    </link>
 2726    <joint name="right_middle_distal_joint" type="revolute">
 2727      <origin xyz="0 0 0.037" rpy="0 0 0" />
 2728      <parent link="right_middle_proximal_link" />
 2729      <child link="right_middle_distal_link" />
 2730      <axis xyz="0 1 0" />
 2731      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2732      <mimic joint="right_middle_proximal_joint" multiplier="1.155" offset="0" />
 2733    </joint>
 2734    <link name="right_middle_tip_link">
 2735      </link>
 2736    <joint name="right_middle_tip_joint" type="fixed">
 2737      <origin xyz="0.012558 0 0.040442" rpy="0 0.4756 0" />
 2738      <parent link="right_middle_distal_link" />
 2739      <child link="right_middle_tip_link" />
 2740      <axis xyz="0 0 0" />
 2741      </joint>
 2742    <link name="right_middle_touch_link">
 2743      <inertial>
 2744        <origin xyz="-0.00319289171453651 -1.92251098651841E-08 0.00297860354010647" rpy="0 0 0" />
 2745        <mass value="0.002" />
 2746        <inertia ixx="1.00486658585813E-08" ixy="-7.87051809312931E-14" ixz="2.25917784171234E-09" iyy="8.23228109049258E-09" iyz="1.50825328552765E-13" izz="4.41272192206512E-09" />
 2747      </inertial>
 2748      <visual>
 2749        <origin xyz="0 0 0" rpy="0 0 0" />
 2750        <geometry>
 2751          <mesh filename="meshes/right_middle_touch_link.STL" />
 2752        </geometry>
 2753        <material name="">
 2754          <color rgba="0.2078 0.2078 0.2078 1" />
 2755        </material>
 2756      </visual>
 2757      <collision>
 2758        <origin xyz="0 0 0" rpy="0 0 0" />
 2759        <geometry>
 2760          <mesh filename="meshes/right_middle_touch_link.STL" />
 2761        </geometry>
 2762      </collision>
 2763    </link>
 2764    <joint name="right_middle_touch_joint" type="fixed">
 2765      <origin xyz="0.015975871997898 0 0.0265894268903603" rpy="0 0.475602221168456 0" />
 2766      <parent link="right_middle_distal_link" />
 2767      <child link="right_middle_touch_link" />
 2768      <axis xyz="0 0 0" />
 2769    </joint>
 2770    <link name="right_ring_proximal_link">
 2771      <inertial>
 2772        <origin xyz="-0.00234494526421452 5.87954755621161E-06 0.019177402549597" rpy="0 0 0" />
 2773        <mass value="0.009" />
 2774        <inertia ixx="3.14177684848335E-07" ixy="3.34382331089976E-11" ixz="-7.78981780892183E-09" iyy="2.97613170150896E-07" iyz="2.41251871804457E-10" izz="1.0211543233675E-07" />
 2775      </inertial>
 2776      <visual>
 2777        <origin xyz="0 0 0" rpy="0 0 0" />
 2778        <geometry>
 2779          <mesh filename="meshes/right_ring_proximal_link.STL" />
 2780        </geometry>
 2781        <material name="">
 2782          <color rgba="0.2078 0.2078 0.2078 1" />
 2783        </material>
 2784      </visual>
 2785      <collision>
 2786        <origin xyz="0 0 0" rpy="0 0 0" />
 2787        <geometry>
 2788          <mesh filename="meshes/right_ring_proximal_link.STL" />
 2789        </geometry>
 2790      </collision>
 2791    </link>
 2792    <joint name="right_ring_proximal_joint" type="revolute">
 2793      <origin xyz="-0.0046709 -0.010037 0.083982" rpy="0.039462 0.14721 0.057932" />
 2794      <parent link="right_base_link" />
 2795      <child link="right_ring_proximal_link" />
 2796      <axis xyz="0 1 0" />
 2797      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2798    </joint>
 2799    <link name="right_ring_distal_link">
 2800      <inertial>
 2801        <origin xyz="0.00382459959210406 7.8017874437751E-08 0.0160343764410312" rpy="0 0 0" />
 2802        <mass value="0.009" />
 2803        <inertia ixx="4.71792497420504E-07" ixy="-6.95225674723301E-13" ixz="-1.26948440940938E-07" iyy="5.06071998616974E-07" iyz="-2.19413968646526E-12" izz="1.15762768100302E-07" />
 2804      </inertial>
 2805      <visual>
 2806        <origin xyz="0 0 0" rpy="0 0 0" />
 2807        <geometry>
 2808          <mesh filename="meshes/right_ring_distal_link.STL" />
 2809        </geometry>
 2810        <material name="">
 2811          <color rgba="0.2078 0.2078 0.2078 1" />
 2812        </material>
 2813      </visual>
 2814      <collision>
 2815        <origin xyz="0 0 0" rpy="0 0 0" />
 2816        <geometry>
 2817          <mesh filename="meshes/right_ring_distal_link.STL" />
 2818        </geometry>
 2819      </collision>
 2820    </link>
 2821    <joint name="right_ring_distal_joint" type="revolute">
 2822      <origin xyz="0 0 0.035" rpy="0 0 0" />
 2823      <parent link="right_ring_proximal_link" />
 2824      <child link="right_ring_distal_link" />
 2825      <axis xyz="0 1 0" />
 2826      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2827      <mimic joint="right_ring_proximal_joint" multiplier="1.155" offset="0" />
 2828    </joint>
 2829    <link name="right_ring_tip_link">
 2830      </link>
 2831    <joint name="right_ring_tip_joint" type="fixed">
 2832      <origin xyz="0.012266 0 0.039501" rpy="0 0.4756 0" />
 2833      <parent link="right_ring_distal_link" />
 2834      <child link="right_ring_tip_link" />
 2835      <axis xyz="0 0 0" />
 2836      </joint>
 2837    <link name="right_ring_touch_link">
 2838      <inertial>
 2839        <origin xyz="-0.00302345770059939 -4.42584829375703E-08 0.0030407600788087" rpy="0 0 0" />
 2840        <mass value="0.002" />
 2841        <inertia ixx="8.20180993934663E-09" ixy="-2.63295949836146E-14" ixz="1.83211342144402E-09" iyy="6.63652036961065E-09" iyz="1.12534283673606E-13" izz="3.61925974724395E-09" />
 2842      </inertial>
 2843      <visual>
 2844        <origin xyz="0 0 0" rpy="0 0 0" />
 2845        <geometry>
 2846          <mesh filename="meshes/right_ring_touch_link.STL" />
 2847        </geometry>
 2848        <material name="">
 2849          <color rgba="0.2078 0.2078 0.2078 1" />
 2850        </material>
 2851      </visual>
 2852      <collision>
 2853        <origin xyz="0 0 0" rpy="0 0 0" />
 2854        <geometry>
 2855          <mesh filename="meshes/right_ring_touch_link.STL" />
 2856        </geometry>
 2857      </collision>
 2858    </link>
 2859    <joint name="right_ring_touch_joint" type="fixed">
 2860      <origin xyz="0.0154392324697935 0 0.0260561041381566" rpy="0 0.475602221168648 0" />
 2861      <parent link="right_ring_distal_link" />
 2862      <child link="right_ring_touch_link" />
 2863      <axis xyz="0 0 0" />
 2864    </joint>
 2865    <link name="right_pinky_proximal_link">
 2866      <inertial>
 2867        <origin xyz="-0.00213212021184178 7.75039446098032E-06 0.0160671583560383" rpy="0 0 0" />
 2868        <mass value="0.009" />
 2869        <inertia ixx="1.97563213550085E-07" ixy="2.23402433057963E-11" ixz="-4.58425663692079E-09" iyy="1.82023043083307E-07" iyz="1.08028441152494E-10" izz="8.21624712033168E-08" />
 2870      </inertial>
 2871      <visual>
 2872        <origin xyz="0 0 0" rpy="0 0 0" />
 2873        <geometry>
 2874          <mesh filename="meshes/right_pinky_proximal_link.STL" />
 2875        </geometry>
 2876        <material name="">
 2877          <color rgba="0.2078 0.2078 0.2078 1" />
 2878        </material>
 2879      </visual>
 2880      <collision>
 2881        <origin xyz="0 0 0" rpy="0 0 0" />
 2882        <geometry>
 2883          <mesh filename="meshes/right_pinky_proximal_link.STL" />
 2884        </geometry>
 2885      </collision>
 2886    </link>
 2887    <joint name="right_pinky_proximal_joint" type="revolute">
 2888      <origin xyz="-0.0023566 -0.029366 0.078694" rpy="0.11815 0.14491 0.17392" />
 2889      <parent link="right_base_link" />
 2890      <child link="right_pinky_proximal_link" />
 2891      <axis xyz="0 1 0" />
 2892      <limit lower="0" upper="1.41" effort="2" velocity="2.2685" />
 2893    </joint>
 2894    <link name="right_pinky_distal_link">
 2895      <inertial>
 2896        <origin xyz="0.00307974197235919 -1.54572112227858E-07 0.0130246967256256" rpy="0 0 0" />
 2897        <mass value="0.009" />
 2898        <inertia ixx="2.70050429038431E-07" ixy="1.68029751000565E-12" ixz="-6.70780254430148E-08" iyy="2.85275081521347E-07" iyz="5.10635117768255E-12" izz="7.90798706854226E-08" />
 2899      </inertial>
 2900      <visual>
 2901        <origin xyz="0 0 0" rpy="0 0 0" />
 2902        <geometry>
 2903          <mesh filename="meshes/right_pinky_distal_link.STL" />
 2904        </geometry>
 2905        <material name="">
 2906          <color rgba="0.2078 0.2078 0.2078 1" />
 2907        </material>
 2908      </visual>
 2909      <collision>
 2910        <origin xyz="0 0 0" rpy="0 0 0" />
 2911        <geometry>
 2912          <mesh filename="meshes/right_pinky_distal_link.STL" />
 2913        </geometry>
 2914      </collision>
 2915    </link>
 2916    <joint name="right_pinky_distal_joint" type="revolute">
 2917      <origin xyz="0 0 0.029" rpy="0 0 0" />
 2918      <parent link="right_pinky_proximal_link" />
 2919      <child link="right_pinky_distal_link" />
 2920      <axis xyz="0 1 0" />
 2921      <limit lower="0" upper="1.63" effort="2" velocity="2.2685" />
 2922      <mimic joint="right_pinky_proximal_joint" multiplier="1.155" offset="0" />
 2923    </joint>
 2924    <link name="right_pinky_tip_link">
 2925      </link>
 2926    <joint name="right_pinky_tip_joint" type="fixed">
 2927      <origin xyz="0.010221 0 0.032918" rpy="0 0.4756 0" />
 2928      <parent link="right_pinky_distal_link" />
 2929      <child link="right_pinky_tip_link" />
 2930      <axis xyz="0 0 0" />
 2931      </joint>
 2932    <link name="right_pinky_touch_link">
 2933      <inertial>
 2934        <origin xyz="-0.00289142401155668 -2.00563398826403E-07 0.00165387959177493" rpy="0 0 0" />
 2935        <mass value="0.002" />
 2936        <inertia ixx="6.91911795672566E-09" ixy="1.21758056374209E-13" ixz="1.42748611971717E-09" iyy="5.34364749688619E-09" iyz="7.16346527443829E-14" izz="3.28289727389894E-09" />
 2937      </inertial>
 2938      <visual>
 2939        <origin xyz="0 0 0" rpy="0 0 0" />
 2940        <geometry>
 2941          <mesh filename="meshes/right_pinky_touch_link.STL" />
 2942        </geometry>
 2943        <material name="">
 2944          <color rgba="0.2078 0.2078 0.2078 1" />
 2945        </material>
 2946      </visual>
 2947      <collision>
 2948        <origin xyz="0 0 0" rpy="0 0 0" />
 2949        <geometry>
 2950          <mesh filename="meshes/right_pinky_touch_link.STL" />
 2951        </geometry>
 2952      </collision>
 2953    </link>
 2954    <joint name="right_pinky_touch_joint" type="fixed">
 2955      <origin xyz="0.01401 0 0.021124" rpy="0 0.4756 0" />
 2956      <parent link="right_pinky_distal_link" />
 2957      <child link="right_pinky_touch_link" />
 2958      <axis xyz="0 0 0" />
 2959    </joint>
 2960  
 2961  
 2962    <link name="head_booster_stereo_rgb_link" />
 2963    <joint name="head_booster_stereo_rgb_joint" type="fixed">
 2964      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" />
 2965      <parent link="head_pitch_link" />
 2966      <child link="head_booster_stereo_rgb_link" />
 2967    </joint>
 2968  
 2969    <link name="waist_booster_stereo_rgb_link" />
 2970    <joint name="waist_booster_stereo_rgb_joint" type="fixed">
 2971      <origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" />
 2972      <parent link="trunk" />
 2973      <child link="waist_booster_stereo_rgb_link" />
 2974    </joint>
 2975  
 2976  </robot>
 2977  
 2978  
 2979  
 2980  
 2981  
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
| 1844 | &lt;link name="left_base_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1845 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1846 | &lt;origin xyz="-0.00526250771717109 0.00339255905687133 0.0521379173026012" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1847 | &lt;mass value="0.238" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1848 | &lt;inertia ixx="2.10902217235295E-05" ixy="-3.91382468722039E-08" ixz="9.20954665152033E-08" iyy="1.44592446991944E-05" iyz="1.10000625250951E-06" izz="7.99782051792634E-06" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1849 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1850 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1851 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1852 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1853 | &lt;mesh filename="meshes/left_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1854 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1855 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1856 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1857 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1858 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1859 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1860 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1861 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1862 | &lt;mesh filename="meshes/left_base_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1863 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1864 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1865 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1866 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1867 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1868 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1869 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1870 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1871 | &lt;mesh filename="meshes/left_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1872 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1873 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1874 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1875 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1876 | name="left_base_joint" | Configuration field | Sets name to "left_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1877 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1878 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1879 | xyz="0 0.07 0" | Configuration field | Sets xyz to "0 0.07 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1880 | rpy="-1.5708 1.5708 0" /&gt; | Configuration field | Sets rpy to "-1.5708 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1881 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1882 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1883 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1884 | link="left_base_link" /&gt; | Configuration field | Sets link to "left_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1885 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1886 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1887 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1888 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1889 | &lt;link name="left_thumb_metacarpal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1890 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1891 | &lt;origin xyz="1.52303696287076E-05 -0.00707240283482268 -0.00420839832903629" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1892 | &lt;mass value="0.01" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1893 | &lt;inertia ixx="1.59238866130872E-07" ixy="4.69114607598503E-09" ixz="4.93233725002151E-10" iyy="1.60911967461756E-07" iyz="1.48144948560702E-08" izz="5.13544258620214E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1894 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1895 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1896 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1897 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1898 | &lt;mesh filename="meshes/left_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1899 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1900 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1901 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1902 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1903 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1904 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1905 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1906 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1907 | &lt;mesh filename="meshes/left_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1908 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1909 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1910 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1911 | &lt;joint name="left_thumb_metacarpal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1912 | &lt;origin xyz="0.0045 -0.019 0.027825" rpy="0 0 0.16787" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1913 | &lt;parent link="left_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1914 | &lt;child link="left_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1915 | &lt;axis xyz="0 0 1" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1916 | &lt;limit lower="0" upper="1.57" effort="0.5" velocity="2.6175" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1917 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1918 | &lt;link name="left_thumb_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1919 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1920 | &lt;origin xyz="-3.69149416382109E-07 -0.0277015790929176 -0.00202668257181579" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1921 | &lt;mass value="0.05" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1922 | &lt;inertia ixx="2.40450829263392E-06" ixy="1.70278763843824E-10" ixz="1.21632944893438E-11" iyy="5.12299191364743E-07" iyz="2.89023502749285E-08" izz="2.56255682995404E-06" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1923 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1924 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1925 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1926 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1927 | &lt;mesh filename="meshes/left_thumb_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1928 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1929 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1930 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1931 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1932 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1933 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1934 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1935 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1936 | &lt;mesh filename="meshes/left_thumb_proximal_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1937 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1938 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1939 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1940 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1941 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1942 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1943 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1944 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1945 | &lt;mesh filename="meshes/left_thumb_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1946 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1947 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1948 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1949 | &lt;joint name="left_thumb_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1950 | &lt;origin xyz="0 -0.014227 0" rpy="-0.17488 0.23736 -0.16787" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1951 | &lt;parent link="left_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1952 | &lt;child link="left_thumb_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1953 | &lt;axis xyz="-1 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1954 | &lt;limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1955 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1956 | &lt;link name="left_thumb_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1957 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1958 | &lt;origin xyz="1.65618684180163E-07 -0.0117550891981016 1.1366609064185E-05" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1959 | &lt;mass value="0.01" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1960 | &lt;inertia ixx="1.6780928553031E-07" ixy="1.91856562375217E-11" ixz="2.69475202672276E-12" iyy="1.15357239984326E-07" iyz="-1.25182560702847E-08" izz="2.1956615213811E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1961 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1962 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1963 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1964 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1965 | &lt;mesh filename="meshes/left_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1966 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1967 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1968 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1969 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1970 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1971 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1972 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1973 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1974 | &lt;mesh filename="meshes/left_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1975 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1976 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1977 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1978 | &lt;joint name="left_thumb_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1979 | &lt;origin xyz="0 -0.052 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1980 | &lt;parent link="left_thumb_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1981 | &lt;child link="left_thumb_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1982 | &lt;axis xyz="-1 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1983 | &lt;limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1984 | &lt;mimic joint="left_thumb_proximal_joint" multiplier="1" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 1985 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1986 | &lt;link name="left_thumb_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1987 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1988 | &lt;joint name="left_thumb_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1989 | &lt;origin xyz="0 -0.026529 -0.0017734" rpy="0.06675 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1990 | &lt;parent link="left_thumb_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1991 | &lt;child link="left_thumb_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1992 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1993 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1994 | &lt;link name="left_thumb_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1995 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1996 | &lt;origin xyz="1.3569875392111E-07 0.000717207158422314 -0.00790252458933401" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1997 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1998 | &lt;inertia ixx="1.67809287404785E-07" ixy="1.93619566820214E-11" ixz="-6.84472317111877E-13" iyy="1.14222234138764E-07" iyz="6.09432087624352E-09" izz="2.20701159969439E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1999 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2000 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2001 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2002 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2003 | &lt;mesh filename="meshes/left_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2004 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2005 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2006 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2007 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2008 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2009 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2010 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2011 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2012 | &lt;mesh filename="meshes/left_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2013 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2014 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2015 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2016 | &lt;joint name="left_thumb_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2017 | &lt;origin xyz="0 -0.013836 0.0076686" rpy="0.17488 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2018 | &lt;parent link="left_thumb_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2019 | &lt;child link="left_thumb_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2020 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2021 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2022 | &lt;link name="left_index_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2023 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2024 | &lt;origin xyz="-0.002235387426012 -3.80544615179342E-06 0.0176439423080373" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2025 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2026 | &lt;inertia ixx="2.51863526940901E-07" ixy="-3.10934654014342E-11" ixz="-6.36901300651623E-09" iyy="2.36343210839019E-07" iyz="-1.71663811116803E-10" izz="9.30397543724724E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2027 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2028 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2029 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2030 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2031 | &lt;mesh filename="meshes/left_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2032 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2033 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2034 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2035 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2036 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2037 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2038 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2039 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2040 | &lt;mesh filename="meshes/left_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2041 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2042 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2043 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2044 | &lt;joint name="left_index_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2045 | &lt;origin xyz="-0.0021349 -0.029578 0.080876" rpy="0.11819 0.14743 0.17422" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2046 | &lt;parent link="left_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2047 | &lt;child link="left_index_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2048 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2049 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2050 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2051 | &lt;link name="left_index_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2052 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2053 | &lt;origin xyz="0.00330165933067644 6.31887000952791E-08 0.0142075801783598" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2054 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2055 | &lt;inertia ixx="3.39958467120803E-07" ixy="-2.00727556234471E-14" ixz="-8.7500943582372E-08" iyy="3.62235423626446E-07" iyz="2.21291910181288E-12" izz="9.10339055645575E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2056 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2057 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2058 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2059 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2060 | &lt;mesh filename="meshes/left_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2061 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2062 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2063 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2064 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2065 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2066 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2067 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2068 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2069 | &lt;mesh filename="meshes/left_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2070 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2071 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2072 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2073 | &lt;joint name="left_index_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2074 | &lt;origin xyz="0 0 0.032" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2075 | &lt;parent link="left_index_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2076 | &lt;child link="left_index_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2077 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2078 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2079 | &lt;mimic joint="left_index_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2080 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2081 | &lt;link name="left_index_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2082 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2083 | &lt;joint name="left_index_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2084 | &lt;origin xyz="0.011097 0 0.035739" rpy="0 0.48723 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2085 | &lt;parent link="left_index_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2086 | &lt;child link="left_index_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2087 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2088 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2089 | &lt;link name="left_index_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2090 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2091 | &lt;origin xyz="-0.00299918181799204 7.01974568750874E-09 0.00252369841562855" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2092 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2093 | &lt;inertia ixx="6.77729843516625E-09" ixy="1.88703692893536E-14" ixz="1.51511606529797E-09" iyy="5.41485427527447E-09" iyz="7.54610125535653E-13" izz="3.19157470008512E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2094 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2095 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2096 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2097 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2098 | &lt;mesh filename="meshes/left_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2099 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2100 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2101 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2102 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2103 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2104 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2105 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2106 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2107 | &lt;mesh filename="meshes/left_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2108 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2109 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2110 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2111 | &lt;joint name="left_index_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2112 | &lt;origin xyz="0.014497 0 0.023303" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2113 | &lt;parent link="left_index_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2114 | &lt;child link="left_index_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2115 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2116 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2117 | &lt;link name="left_middle_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2118 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2119 | &lt;origin xyz="-0.00222419445309931 -3.61990820813788E-06 0.0203049526045434" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2120 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2121 | &lt;inertia ixx="3.66885320718611E-07" ixy="-3.6430334370348E-11" ixz="-9.77995332041373E-09" iyy="3.5252138716754E-07" iyz="-2.58098211906242E-10" izz="1.12242284171831E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2122 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2123 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2124 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2125 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2126 | &lt;mesh filename="meshes/left_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2127 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2128 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2129 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2130 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2131 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2132 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2133 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2134 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2135 | &lt;mesh filename="meshes/left_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2136 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2137 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2138 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2139 | &lt;joint name="left_middle_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2140 | &lt;origin xyz="-0.0045935 -0.010061 0.084993" rpy="0.039468 0.1483 0.057975" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2141 | &lt;parent link="left_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2142 | &lt;child link="left_middle_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2143 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2144 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2145 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2146 | &lt;link name="left_middle_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2147 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2148 | &lt;origin xyz="0.00189418007863382 -2.26465967662765E-08 0.0168711148865022" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2149 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2150 | &lt;inertia ixx="5.40534108976802E-07" ixy="2.94130244214777E-12" ixz="-8.35162930404456E-08" iyy="5.49812279010797E-07" iyz="7.84699400870312E-13" izz="9.55606707448008E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2151 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2152 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2153 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2154 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2155 | &lt;mesh filename="meshes/left_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2156 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2157 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2158 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2159 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2160 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2161 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2162 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2163 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2164 | &lt;mesh filename="meshes/left_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2165 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2166 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2167 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2168 | &lt;joint name="left_middle_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2169 | &lt;origin xyz="0 0 0.037" rpy="0 0.12654 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2170 | &lt;parent link="left_middle_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2171 | &lt;child link="left_middle_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2172 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2173 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2174 | &lt;mimic joint="left_middle_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2175 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2176 | &lt;link name="left_middle_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2177 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2178 | &lt;joint name="left_middle_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2179 | &lt;origin xyz="0.0073534 0 0.041703" rpy="0 0.34907 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2180 | &lt;parent link="left_middle_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2181 | &lt;child link="left_middle_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2182 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2183 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2184 | &lt;link name="left_middle_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2185 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2186 | &lt;origin xyz="-0.00319288866167638 -2.94334979245373E-08 0.00297859877777221" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2187 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2188 | &lt;inertia ixx="1.00486919311226E-08" ixy="-5.43894280644511E-14" ixz="2.25918051958301E-09" iyy="8.23231100847473E-09" iyz="1.97875022250685E-13" izz="4.41272539147384E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2189 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2190 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2191 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2192 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2193 | &lt;mesh filename="meshes/left_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2194 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2195 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2196 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2197 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2198 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2199 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2200 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2201 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2202 | &lt;mesh filename="meshes/left_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2203 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2204 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2205 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2206 | &lt;joint name="left_middle_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2207 | &lt;origin xyz="0.012493 0 0.028393" rpy="0 0.34907 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2208 | &lt;parent link="left_middle_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2209 | &lt;child link="left_middle_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2210 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2211 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2212 | &lt;link name="left_ring_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2213 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2214 | &lt;origin xyz="-0.00234461360118865 -5.32058096490429E-06 0.0191785931520923" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2215 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2216 | &lt;inertia ixx="3.14182210853629E-07" ixy="-3.44825864493725E-11" ixz="-7.78011903077364E-09" iyy="2.97623388067888E-07" iyz="-2.45023710126397E-10" izz="1.02120946203075E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2217 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2218 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2219 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2220 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2221 | &lt;mesh filename="meshes/left_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2222 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2223 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2224 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2225 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2226 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2227 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2228 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2229 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2230 | &lt;mesh filename="meshes/left_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2231 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2232 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2233 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2234 | &lt;joint name="left_ring_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2235 | &lt;origin xyz="-0.0046877 0.010026 0.083982" rpy="-0.039462 0.14721 -0.057932" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2236 | &lt;parent link="left_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2237 | &lt;child link="left_ring_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2238 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2239 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2240 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2241 | &lt;link name="left_ring_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2242 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2243 | &lt;origin xyz="0.00177053636256925 6.44490570182732E-08 0.0163889588075686" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2244 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2245 | &lt;inertia ixx="4.97910632685663E-07" ixy="-7.13155362656436E-13" ixz="-7.8333106177264E-08" iyy="5.06076323023651E-07" iyz="-3.12724415128725E-12" izz="8.96496585961614E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2246 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2247 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2248 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2249 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2250 | &lt;mesh filename="meshes/left_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2251 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2252 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2253 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2254 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2255 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2256 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2257 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2258 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2259 | &lt;mesh filename="meshes/left_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2260 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2261 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2262 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2263 | &lt;joint name="left_ring_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2264 | &lt;origin xyz="0 0 0.035" rpy="0 0.12654 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2265 | &lt;parent link="left_ring_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2266 | &lt;child link="left_ring_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2267 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2268 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2269 | &lt;mimic joint="left_ring_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2270 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2271 | &lt;link name="left_ring_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2272 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2273 | &lt;joint name="left_ring_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2274 | &lt;origin xyz="0.0071824 0 0.040734" rpy="0 0.34907 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2275 | &lt;parent link="left_ring_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2276 | &lt;child link="left_ring_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2277 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2278 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2279 | &lt;link name="left_ring_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2280 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2281 | &lt;origin xyz="-0.00302345977584328 -4.05745081005771E-08 0.00304075994548066" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2282 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2283 | &lt;inertia ixx="8.20180397723655E-09" ixy="-4.46948642471342E-14" ixz="1.83211397314813E-09" iyy="6.6365125312521E-09" iyz="5.98352266349244E-14" izz="3.6192579315874E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2284 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2285 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2286 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2287 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2288 | &lt;mesh filename="meshes/left_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2289 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2290 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2291 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2292 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2293 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2294 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2295 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2296 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2297 | &lt;mesh filename="meshes/left_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2298 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2299 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2300 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2301 | &lt;joint name="left_ring_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2302 | &lt;origin xyz="0.012028 0 0.027796" rpy="0 0.34907 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2303 | &lt;parent link="left_ring_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2304 | &lt;child link="left_ring_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2305 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2306 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2307 | &lt;link name="left_pinky_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2308 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2309 | &lt;origin xyz="-0.00213266608574047 -7.02260316783054E-06 0.0160680350593264" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2310 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2311 | &lt;inertia ixx="1.97554078210582E-07" ixy="-1.34133676966674E-11" ixz="-4.58601823842206E-09" iyy="1.82022483454667E-07" iyz="-1.01838144940486E-10" izz="8.21758160050774E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2312 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2313 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2314 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2315 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2316 | &lt;mesh filename="meshes/left_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2317 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2318 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2319 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2320 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2321 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2322 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2323 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2324 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2325 | &lt;mesh filename="meshes/left_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2326 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2327 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2328 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2329 | &lt;joint name="left_pinky_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2330 | &lt;origin xyz="-0.0023733 0.029356 0.078694" rpy="-0.11815 0.14491 -0.17392" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2331 | &lt;parent link="left_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2332 | &lt;child link="left_pinky_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2333 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2334 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2335 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2336 | &lt;link name="left_pinky_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2337 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2338 | &lt;origin xyz="0.00307951040509596 -1.22880919793678E-07 0.0130238921688021" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2339 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2340 | &lt;inertia ixx="2.70011721564217E-07" ixy="-3.87297641763705E-13" ixz="-6.70652466728246E-08" iyy="2.85232998853131E-07" iyz="2.31120225284722E-12" izz="7.90738051832137E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2341 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2342 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2343 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2344 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2345 | &lt;mesh filename="meshes/left_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2346 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2347 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2348 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2349 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2350 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2351 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2352 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2353 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2354 | &lt;mesh filename="meshes/left_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2355 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2356 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2357 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2358 | &lt;joint name="left_pinky_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2359 | &lt;origin xyz="0 0 0.029" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2360 | &lt;parent link="left_pinky_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2361 | &lt;child link="left_pinky_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2362 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2363 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2364 | &lt;mimic joint="left_pinky_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2365 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2366 | &lt;link name="left_pinky_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2367 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2368 | &lt;joint name="left_pinky_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2369 | &lt;origin xyz="0.010221 0 0.032918" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2370 | &lt;parent link="left_pinky_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2371 | &lt;child link="left_pinky_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2372 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2373 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2374 | &lt;link name="left_pinky_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2375 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2376 | &lt;origin xyz="-0.00289141700902749 -2.11561558237372E-07 0.00165388079364141" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2377 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2378 | &lt;inertia ixx="6.9191441933911E-09" ixy="1.05433982553728E-13" ixz="1.42746467369115E-09" iyy="5.34360711670272E-09" iyz="-7.73258724722553E-14" izz="3.28292125954561E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2379 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2380 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2381 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2382 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2383 | &lt;mesh filename="meshes/left_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2384 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2385 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2386 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2387 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2388 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2389 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2390 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2391 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2392 | &lt;mesh filename="meshes/left_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2393 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2394 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2395 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2396 | &lt;joint name="left_pinky_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2397 | &lt;origin xyz="0.01401 0 0.021124" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2398 | &lt;parent link="left_pinky_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2399 | &lt;child link="left_pinky_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2400 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2401 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2411 | &lt;link name="right_base_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2412 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2413 | &lt;origin xyz="-0.0052437813922142 -0.00340380255263376 0.0521266765719498" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2414 | &lt;mass value="0.238" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2415 | &lt;inertia ixx="2.10911666669912E-05" ixy="3.86322047662032E-08" ixz="9.36399145709391E-08" iyy="1.44621914759073E-05" iyz="-1.09576502000447E-06" izz="7.99811499549963E-06" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2416 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2417 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2418 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2419 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2420 | &lt;mesh filename="meshes/right_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2421 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2422 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2423 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2424 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2425 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2426 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2427 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2428 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2429 | &lt;mesh filename="meshes/right_base_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2430 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2431 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2432 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2433 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2434 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2435 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2436 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2437 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2438 | &lt;mesh filename="meshes/right_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2439 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2440 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2441 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2442 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2443 | name="right_base_joint" | Configuration field | Sets name to "right_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2444 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2445 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2446 | xyz="0 -0.07 0" | Configuration field | Sets xyz to "0 -0.07 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2447 | rpy="1.5708 1.5708 0" /&gt; | Configuration field | Sets rpy to "1.5708 1.5708 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2448 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2449 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2450 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2451 | link="right_base_link" /&gt; | Configuration field | Sets link to "right_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2452 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2453 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2454 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2455 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2456 | &lt;link name="right_thumb_metacarpal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2457 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2458 | &lt;origin xyz="1.51105893291953E-05 0.00707242532016975 -0.00420847293427094" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2459 | &lt;mass value="0.01" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2460 | &lt;inertia ixx="1.59239837111329E-07" ixy="-4.69100836631313E-09" ixz="4.92933775261579E-10" iyy="1.60913456568321E-07" iyz="-1.48146725871811E-08" izz="5.13550255314669E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2461 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2462 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2463 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2464 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2465 | &lt;mesh filename="meshes/right_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2466 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2467 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2468 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2469 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2470 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2471 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2472 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2473 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2474 | &lt;mesh filename="meshes/right_thumb_metacarpal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2475 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2476 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2477 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2478 | &lt;joint name="right_thumb_metacarpal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2479 | &lt;origin xyz="0.005619 0.019867 0.027825" rpy="0 0 -0.16787" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2480 | &lt;parent link="right_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2481 | &lt;child link="right_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2482 | &lt;axis xyz="0 0 -1" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2483 | &lt;limit lower="0" upper="1.57" effort="0.5" velocity="2.6175" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2484 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2485 | &lt;link name="right_thumb_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2486 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2487 | &lt;origin xyz="-4.69719500198473E-07 0.0277015013193164 -0.00202656319478134" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2488 | &lt;mass value="0.05" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2489 | &lt;inertia ixx="2.40451952538979E-06" ixy="-1.31092767621418E-10" ixz="8.32477243895752E-12" iyy="5.12323837647516E-07" iyz="-2.89154745634785E-08" izz="2.56254219597565E-06" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2490 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2491 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2492 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2493 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2494 | &lt;mesh filename="meshes/right_thumb_proximal_visual_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2495 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2496 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2497 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2498 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2499 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2500 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2501 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2502 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2503 | &lt;mesh filename="meshes/right_thumb_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2504 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2505 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2506 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2507 | &lt;joint name="right_thumb_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2508 | &lt;origin xyz="0 0.014227 0" rpy="0.17488 0.23736 0.16787" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2509 | &lt;parent link="right_thumb_metacarpal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2510 | &lt;child link="right_thumb_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2511 | &lt;axis xyz="1 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2512 | &lt;limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2513 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2514 | &lt;link name="right_thumb_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2515 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2516 | &lt;origin xyz="-5.88258312894663E-09 0.0117544716247141 1.13324397438934E-05" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2517 | &lt;mass value="0.01" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2518 | &lt;inertia ixx="1.67793545309794E-07" ixy="7.1592784782531E-12" ixz="-6.80095370887263E-12" iyy="1.15362128819332E-07" iyz="1.2517499089377E-08" izz="2.19553178338424E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2519 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2520 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2521 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2522 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2523 | &lt;mesh filename="meshes/right_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2524 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2525 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2526 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2527 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2528 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2529 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2530 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2531 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2532 | &lt;mesh filename="meshes/right_thumb_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2533 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2534 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2535 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2536 | &lt;joint name="right_thumb_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2537 | &lt;origin xyz="0 0.052 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2538 | &lt;parent link="right_thumb_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2539 | &lt;child link="right_thumb_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2540 | &lt;axis xyz="1 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2541 | &lt;limit lower="0" upper="1.03" effort="1.1" velocity="2.5303" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2542 | &lt;mimic joint="right_thumb_proximal_joint" multiplier="1" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2543 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2544 | &lt;link name="right_thumb_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2545 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2546 | &lt;joint name="right_thumb_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2547 | &lt;origin xyz="0 0.0265287811635831 -0.00177344281307929" rpy="-0.0667504507189062 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2548 | &lt;parent link="right_thumb_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2549 | &lt;child link="right_thumb_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2550 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2551 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2552 | &lt;link name="right_thumb_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2553 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2554 | &lt;origin xyz="-1.1806027010175E-08 -0.00152252748962305 -0.00778417824955365" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2555 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2556 | &lt;inertia ixx="1.67793545299225E-07" ixy="7.5594784738105E-12" ixz="-6.38541374289843E-12" iyy="1.14159537766499E-07" iyz="5.47195888787862E-09" izz="2.20755769355424E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2557 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2558 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2559 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2560 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2561 | &lt;mesh filename="meshes/right_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2562 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2563 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2564 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2565 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2566 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2567 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2568 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2569 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2570 | &lt;mesh filename="meshes/right_thumb_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2571 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2572 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2573 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2574 | &lt;joint name="right_thumb_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2575 | &lt;origin xyz="0 0.0137927522748974 0.00767659940411662" rpy="-0.0667504507189062 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2576 | &lt;parent link="right_thumb_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2577 | &lt;child link="right_thumb_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2578 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2579 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2580 | &lt;link name="right_index_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2581 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2582 | &lt;origin xyz="-0.00223495193199565 3.15874577787312E-06 0.0176402020341366" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2583 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2584 | &lt;inertia ixx="2.51945688372283E-07" ixy="1.19772964297278E-11" ixz="-6.37275644668917E-09" iyy="2.36435336139899E-07" iyz="1.65019165740599E-10" izz="9.30351046594029E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2585 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2586 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2587 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2588 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2589 | &lt;mesh filename="meshes/right_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2590 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2591 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2592 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2593 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2594 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2595 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2596 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2597 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2598 | &lt;mesh filename="meshes/right_index_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2599 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2600 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2601 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2602 | &lt;joint name="right_index_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2603 | &lt;origin xyz="-0.0021181 0.029568 0.080876" rpy="-0.11819 0.14743 -0.17422" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2604 | &lt;parent link="right_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2605 | &lt;child link="right_index_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2606 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2607 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2608 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2609 | &lt;link name="right_index_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2610 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2611 | &lt;origin xyz="0.00330169965345207 1.80502678033545E-07 0.0142076903844267" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2612 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2613 | &lt;inertia ixx="3.39968050760851E-07" ixy="-2.72439842925177E-12" ixz="-8.75041192697868E-08" iyy="3.62244794159632E-07" iyz="-3.69168934117452E-12" izz="9.1034511229316E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2614 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2615 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2616 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2617 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2618 | &lt;mesh filename="meshes/right_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2619 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2620 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2621 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2622 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2623 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2624 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2625 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2626 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2627 | &lt;mesh filename="meshes/right_index_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2628 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2629 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2630 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2631 | &lt;joint name="right_index_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2632 | &lt;origin xyz="0 0 0.032" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2633 | &lt;parent link="right_index_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2634 | &lt;child link="right_index_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2635 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2636 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2637 | &lt;mimic joint="right_index_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2638 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2639 | &lt;link name="right_index_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2640 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2641 | &lt;joint name="right_index_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2642 | &lt;origin xyz="0.011097 0 0.035739" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2643 | &lt;parent link="right_index_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2644 | &lt;child link="right_index_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2645 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2646 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2647 | &lt;link name="right_index_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2648 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2649 | &lt;origin xyz="-0.00299911641156304 0.00249742609184543 -0.000361457745670764" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2650 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2651 | &lt;inertia ixx="6.77691690725075E-09" ixy="1.49925053858217E-09" ixz="-2.16894115716066E-10" iyy="3.23801290825914E-09" iyz="3.14646833837905E-10" izz="5.36791538949697E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2652 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2653 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2654 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2655 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2656 | &lt;mesh filename="meshes/right_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2657 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2658 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2659 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2660 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2661 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2662 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2663 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2664 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2665 | &lt;mesh filename="meshes/right_index_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2666 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2667 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2668 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2669 | &lt;joint name="right_index_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2670 | &lt;origin xyz="0.014497 0 0.023303" rpy="1.7145 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2671 | &lt;parent link="right_index_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2672 | &lt;child link="right_index_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2673 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2674 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2675 | &lt;link name="right_middle_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2676 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2677 | &lt;origin xyz="-0.00222511101223747 5.25632286623237E-06 0.0203007776295123" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2678 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2679 | &lt;inertia ixx="3.6699623719538E-07" ixy="2.68340899395639E-11" ixz="-9.79836587937102E-09" iyy="3.52645347928613E-07" iyz="2.5786558273981E-10" izz="1.12233932527467E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2680 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2681 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2682 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2683 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2684 | &lt;mesh filename="meshes/right_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2685 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2686 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2687 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2688 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2689 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2690 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2691 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2692 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2693 | &lt;mesh filename="meshes/right_middle_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2694 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2695 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2696 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2697 | &lt;joint name="right_middle_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2698 | &lt;origin xyz="-0.0045767 0.010051 0.084993" rpy="-0.039468 0.1483 -0.057975" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2699 | &lt;parent link="right_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2700 | &lt;child link="right_middle_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2701 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2702 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2703 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2704 | &lt;link name="right_middle_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2705 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2706 | &lt;origin xyz="0.00400815246049972 -2.93852058033672E-08 0.0164973984498919" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2707 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2708 | &lt;inertia ixx="5.12550471641205E-07" ixy="2.4957446124327E-12" ixz="-1.36569370373267E-07" iyy="5.4982769389762E-07" iyz="1.1510593712868E-12" izz="1.23560211132881E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2709 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2710 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2711 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2712 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2713 | &lt;mesh filename="meshes/right_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2714 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2715 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2716 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2717 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2718 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2719 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2720 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2721 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2722 | &lt;mesh filename="meshes/right_middle_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2723 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2724 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2725 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2726 | &lt;joint name="right_middle_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2727 | &lt;origin xyz="0 0 0.037" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2728 | &lt;parent link="right_middle_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2729 | &lt;child link="right_middle_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2730 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2731 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2732 | &lt;mimic joint="right_middle_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2733 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2734 | &lt;link name="right_middle_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2735 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2736 | &lt;joint name="right_middle_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2737 | &lt;origin xyz="0.012558 0 0.040442" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2738 | &lt;parent link="right_middle_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2739 | &lt;child link="right_middle_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2740 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2741 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2742 | &lt;link name="right_middle_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2743 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2744 | &lt;origin xyz="-0.00319289171453651 -1.92251098651841E-08 0.00297860354010647" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2745 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2746 | &lt;inertia ixx="1.00486658585813E-08" ixy="-7.87051809312931E-14" ixz="2.25917784171234E-09" iyy="8.23228109049258E-09" iyz="1.50825328552765E-13" izz="4.41272192206512E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2747 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2748 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2749 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2750 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2751 | &lt;mesh filename="meshes/right_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2752 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2753 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2754 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2755 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2756 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2757 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2758 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2759 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2760 | &lt;mesh filename="meshes/right_middle_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2761 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2762 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2763 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2764 | &lt;joint name="right_middle_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2765 | &lt;origin xyz="0.015975871997898 0 0.0265894268903603" rpy="0 0.475602221168456 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2766 | &lt;parent link="right_middle_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2767 | &lt;child link="right_middle_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2768 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2769 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2770 | &lt;link name="right_ring_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2771 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2772 | &lt;origin xyz="-0.00234494526421452 5.87954755621161E-06 0.019177402549597" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2773 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2774 | &lt;inertia ixx="3.14177684848335E-07" ixy="3.34382331089976E-11" ixz="-7.78981780892183E-09" iyy="2.97613170150896E-07" iyz="2.41251871804457E-10" izz="1.0211543233675E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2775 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2776 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2777 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2778 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2779 | &lt;mesh filename="meshes/right_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2780 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2781 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2782 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2783 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2784 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2785 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2786 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2787 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2788 | &lt;mesh filename="meshes/right_ring_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2789 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2790 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2791 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2792 | &lt;joint name="right_ring_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2793 | &lt;origin xyz="-0.0046709 -0.010037 0.083982" rpy="0.039462 0.14721 0.057932" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2794 | &lt;parent link="right_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2795 | &lt;child link="right_ring_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2796 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2797 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2798 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2799 | &lt;link name="right_ring_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2800 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2801 | &lt;origin xyz="0.00382459959210406 7.8017874437751E-08 0.0160343764410312" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2802 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2803 | &lt;inertia ixx="4.71792497420504E-07" ixy="-6.95225674723301E-13" ixz="-1.26948440940938E-07" iyy="5.06071998616974E-07" iyz="-2.19413968646526E-12" izz="1.15762768100302E-07" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2804 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2805 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2806 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2807 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2808 | &lt;mesh filename="meshes/right_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2809 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2810 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2811 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2812 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2813 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2814 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2815 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2816 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2817 | &lt;mesh filename="meshes/right_ring_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2818 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2819 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2820 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2821 | &lt;joint name="right_ring_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2822 | &lt;origin xyz="0 0 0.035" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2823 | &lt;parent link="right_ring_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2824 | &lt;child link="right_ring_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2825 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2826 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2827 | &lt;mimic joint="right_ring_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2828 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2829 | &lt;link name="right_ring_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2830 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2831 | &lt;joint name="right_ring_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2832 | &lt;origin xyz="0.012266 0 0.039501" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2833 | &lt;parent link="right_ring_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2834 | &lt;child link="right_ring_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2835 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2836 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2837 | &lt;link name="right_ring_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2838 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2839 | &lt;origin xyz="-0.00302345770059939 -4.42584829375703E-08 0.0030407600788087" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2840 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2841 | &lt;inertia ixx="8.20180993934663E-09" ixy="-2.63295949836146E-14" ixz="1.83211342144402E-09" iyy="6.63652036961065E-09" iyz="1.12534283673606E-13" izz="3.61925974724395E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2842 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2843 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2844 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2845 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2846 | &lt;mesh filename="meshes/right_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2847 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2848 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2849 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2850 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2851 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2852 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2853 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2854 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2855 | &lt;mesh filename="meshes/right_ring_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2856 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2857 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2858 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2859 | &lt;joint name="right_ring_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2860 | &lt;origin xyz="0.0154392324697935 0 0.0260561041381566" rpy="0 0.475602221168648 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2861 | &lt;parent link="right_ring_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2862 | &lt;child link="right_ring_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2863 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2864 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2865 | &lt;link name="right_pinky_proximal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2866 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2867 | &lt;origin xyz="-0.00213212021184178 7.75039446098032E-06 0.0160671583560383" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2868 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2869 | &lt;inertia ixx="1.97563213550085E-07" ixy="2.23402433057963E-11" ixz="-4.58425663692079E-09" iyy="1.82023043083307E-07" iyz="1.08028441152494E-10" izz="8.21624712033168E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2870 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2871 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2872 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2873 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2874 | &lt;mesh filename="meshes/right_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2875 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2876 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2877 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2878 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2879 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2880 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2881 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2882 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2883 | &lt;mesh filename="meshes/right_pinky_proximal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2884 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2885 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2886 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2887 | &lt;joint name="right_pinky_proximal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2888 | &lt;origin xyz="-0.0023566 -0.029366 0.078694" rpy="0.11815 0.14491 0.17392" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2889 | &lt;parent link="right_base_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2890 | &lt;child link="right_pinky_proximal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2891 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2892 | &lt;limit lower="0" upper="1.41" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2893 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2894 | &lt;link name="right_pinky_distal_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2895 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2896 | &lt;origin xyz="0.00307974197235919 -1.54572112227858E-07 0.0130246967256256" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2897 | &lt;mass value="0.009" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2898 | &lt;inertia ixx="2.70050429038431E-07" ixy="1.68029751000565E-12" ixz="-6.70780254430148E-08" iyy="2.85275081521347E-07" iyz="5.10635117768255E-12" izz="7.90798706854226E-08" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2899 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2900 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2901 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2902 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2903 | &lt;mesh filename="meshes/right_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2904 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2905 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2906 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2907 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2908 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2909 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2910 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2911 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2912 | &lt;mesh filename="meshes/right_pinky_distal_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2913 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2914 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2915 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2916 | &lt;joint name="right_pinky_distal_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2917 | &lt;origin xyz="0 0 0.029" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2918 | &lt;parent link="right_pinky_proximal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2919 | &lt;child link="right_pinky_distal_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2920 | &lt;axis xyz="0 1 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2921 | &lt;limit lower="0" upper="1.63" effort="2" velocity="2.2685" /&gt; | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2922 | &lt;mimic joint="right_pinky_proximal_joint" multiplier="1.155" offset="0" /&gt; | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2923 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2924 | &lt;link name="right_pinky_tip_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2925 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2926 | &lt;joint name="right_pinky_tip_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2927 | &lt;origin xyz="0.010221 0 0.032918" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2928 | &lt;parent link="right_pinky_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2929 | &lt;child link="right_pinky_tip_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2930 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2931 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2932 | &lt;link name="right_pinky_touch_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2933 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2934 | &lt;origin xyz="-0.00289142401155668 -2.00563398826403E-07 0.00165387959177493" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2935 | &lt;mass value="0.002" /&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2936 | &lt;inertia ixx="6.91911795672566E-09" ixy="1.21758056374209E-13" ixz="1.42748611971717E-09" iyy="5.34364749688619E-09" iyz="7.16346527443829E-14" izz="3.28289727389894E-09" /&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2937 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2938 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2939 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2940 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2941 | &lt;mesh filename="meshes/right_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2942 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2943 | &lt;material name=""&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2944 | &lt;color rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2945 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2946 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2947 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2948 | &lt;origin xyz="0 0 0" rpy="0 0 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2949 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2950 | &lt;mesh filename="meshes/right_pinky_touch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2951 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2952 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2953 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2954 | &lt;joint name="right_pinky_touch_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2955 | &lt;origin xyz="0.01401 0 0.021124" rpy="0 0.4756 0" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2956 | &lt;parent link="right_pinky_distal_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2957 | &lt;child link="right_pinky_touch_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2958 | &lt;axis xyz="0 0 0" /&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2959 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2960 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2961 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2962 | &lt;link name="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2963 | &lt;joint name="head_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2964 | &lt;origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2965 | &lt;parent link="head_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2966 | &lt;child link="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2967 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2968 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2969 | &lt;link name="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2970 | &lt;joint name="waist_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2971 | &lt;origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2972 | &lt;parent link="trunk" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2973 | &lt;child link="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2974 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2975 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2976 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 2977 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2978 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2979 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2980 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2981 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

