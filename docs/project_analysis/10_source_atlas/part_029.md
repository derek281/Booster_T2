# Source atlas · Part 29

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_028.md) · [Next part](part_030.md)

<a id="f-4307f080e935f7"></a>

#### 10.220 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_JZgripper/T2_31dof_JZgripper.urdf

- Package and format — · xml · mode depends on caller. 2839 lines.
- Role T2 31dof JZgripper — Robot descriptions, meshes and simulation assets.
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
 1850  
 1851  
 1852  
 1853  
 1854  
 1855  
 1856  
 1857  
 1858  
 1859  <link
 1860      name="left_JZ_base_link">
 1861      <inertial>
 1862        <origin
 1863          xyz="-0.00473369666263078 0.000235956784116321 -0.0608228433401642"
 1864          rpy="0 0 0" />
 1865        <mass
 1866          value="0.149856577681617" />
 1867        <inertia
 1868          ixx="0.00018830674510593"
 1869          ixy="-6.78422090666385E-08"
 1870          ixz="-1.96182253543102E-05"
 1871          iyy="0.000106763841779269"
 1872          iyz="1.81634805776435E-07"
 1873          izz="0.000171533715802352" />
 1874      </inertial>
 1875      <visual>
 1876        <origin
 1877          xyz="0 0 0"
 1878          rpy="0 0 0" />
 1879        <geometry>
 1880          <mesh
 1881            filename="meshes/left_JZ_base_link.STL" />
 1882        </geometry>
 1883        <material
 1884          name="">
 1885          <color
 1886            rgba="0.2078 0.2078 0.2078 1" />
 1887        </material>
 1888      </visual>
 1889      <collision>
 1890        <origin
 1891          xyz="0 0 0"
 1892          rpy="0 0 0" />
 1893        <geometry>
 1894          <mesh
 1895            filename="meshes/left_JZ_base_link.STL" />
 1896        </geometry>
 1897      </collision>
 1898    </link>
 1899  <joint
 1900      name="left_base_joint"
 1901      type="fixed">
 1902      <origin
 1903        xyz="0.076 0.1585 0"
 1904        rpy="1.5708 0 1.8326" />
 1905      <parent
 1906        link="left_wrist_roll_link" />
 1907      <child
 1908        link="left_JZ_base_link" />
 1909      <axis
 1910        xyz="0 0 0" />
 1911    </joint>
 1912  
 1913  
 1914    <link
 1915      name="left_link1">
 1916      <inertial>
 1917        <origin
 1918          xyz="0.0115012193603452 0.0137058307430064 -0.00861235542549358"
 1919          rpy="0 0 0" />
 1920        <mass
 1921          value="0.02093495331508" />
 1922        <inertia
 1923          ixx="6.73989068995237E-06"
 1924          ixy="-3.95839022559359E-06"
 1925          ixz="2.01490719917717E-07"
 1926          iyy="5.2567343731997E-06"
 1927          iyz="3.13955918088435E-07"
 1928          izz="1.15095149501083E-05" />
 1929      </inertial>
 1930      <visual>
 1931        <origin
 1932          xyz="0 0 0"
 1933          rpy="0 0 0" />
 1934        <geometry>
 1935          <mesh
 1936            filename="meshes/left_link1.STL" />
 1937        </geometry>
 1938        <material
 1939          name="">
 1940          <color
 1941            rgba="0.2078 0.2078 0.2078 1" />
 1942        </material>
 1943      </visual>
 1944      <collision>
 1945        <origin
 1946          xyz="0 0 0"
 1947          rpy="0 0 0" />
 1948        <geometry>
 1949          <mesh
 1950            filename="meshes/left_link1.STL" />
 1951        </geometry>
 1952      </collision>
 1953    </link>
 1954    <joint
 1955      name="left_joint1"
 1956      type="revolute">
 1957      <origin
 1958        xyz="0.022786 0.042961 -0.059233"
 1959        rpy="0 -0.2618 0" />
 1960      <parent
 1961        link="left_JZ_base_link" />
 1962      <child
 1963        link="left_link1" />
 1964      <axis
 1965        xyz="0 0 -1" />
 1966      <limit
 1967        lower="0"
 1968        upper="0.925"
 1969        effort="100"
 1970        velocity="1" />
 1971    </joint>
 1972    <link
 1973      name="left_link3">
 1974      <inertial>
 1975        <origin
 1976          xyz="0.0281972854196237 -0.0278445505366139 -0.00938621959400143"
 1977          rpy="0 0 0" />
 1978        <mass
 1979          value="0.0203237501202117" />
 1980        <inertia
 1981          ixx="8.44286661949908E-07"
 1982          ixy="4.18698059122221E-07"
 1983          ixz="2.15036107726852E-12"
 1984          iyy="4.90959334176647E-06"
 1985          iyz="2.50859869970747E-14"
 1986          izz="4.88890712917801E-06" />
 1987      </inertial>
 1988      <visual>
 1989        <origin
 1990          xyz="0 0 0"
 1991          rpy="0 0 0" />
 1992        <geometry>
 1993          <mesh
 1994            filename="meshes/left_link3.STL" />
 1995        </geometry>
 1996        <material
 1997          name="">
 1998          <color
 1999            rgba="0.2078 0.2078 0.2078 1" />
 2000        </material>
 2001      </visual>
 2002      <collision>
 2003        <origin
 2004          xyz="0 0 0"
 2005          rpy="0 0 0" />
 2006        <geometry>
 2007          <mesh
 2008            filename="meshes/left_link3.STL" />
 2009        </geometry>
 2010      </collision>
 2011    </link>
 2012    <joint
 2013      name="left_joint3"
 2014      type="revolute">
 2015      <origin
 2016        xyz="0.043182 0.04579 0"
 2017        rpy="0 0 0" />
 2018      <parent
 2019        link="left_link1" />
 2020      <child
 2021        link="left_link3" />
 2022      <axis
 2023        xyz="0 0 -1" />
 2024      <limit
 2025        lower="-0.925"
 2026        upper="0"
 2027        effort="100"
 2028        velocity="1" />
 2029      <mimic
 2030        joint="left_joint1"
 2031        multiplier="-1"
 2032        offset="0" />
 2033    </joint>
 2034    <link
 2035      name="left_link2">
 2036      <inertial>
 2037        <origin
 2038          xyz="0.0105744231181954 -0.0122453518603421 -0.0114433659540572"
 2039          rpy="0 0 0" />
 2040        <mass
 2041          value="0.0316631540861347" />
 2042        <inertia
 2043          ixx="1.05927284042654E-05"
 2044          ixy="6.10689347695809E-06"
 2045          ixz="1.97264023531489E-07"
 2046          iyy="8.10377382222261E-06"
 2047          iyz="-3.18047314667756E-07"
 2048          izz="1.8172684743536E-05" />
 2049      </inertial>
 2050      <visual>
 2051        <origin
 2052          xyz="0 0 0"
 2053          rpy="0 0 0" />
 2054        <geometry>
 2055          <mesh
 2056            filename="meshes/left_link2.STL" />
 2057        </geometry>
 2058        <material
 2059          name="">
 2060          <color
 2061            rgba="0.2078 0.2078 0.2078 1" />
 2062        </material>
 2063      </visual>
 2064      <collision>
 2065        <origin
 2066          xyz="0 0 0"
 2067          rpy="0 0 0" />
 2068        <geometry>
 2069          <mesh
 2070            filename="meshes/left_link2.STL" />
 2071        </geometry>
 2072      </collision>
 2073    </link>
 2074    <joint
 2075      name="left_joint2"
 2076      type="revolute">
 2077      <origin
 2078        xyz="0.022786 -0.043039 -0.059233"
 2079        rpy="0 -0.2618 0" />
 2080      <parent
 2081        link="left_JZ_base_link" />
 2082      <child
 2083        link="left_link2" />
 2084      <axis
 2085        xyz="0 0 -1" />
 2086      <limit
 2087        lower="-0.925"
 2088        upper="0"
 2089        effort="100"
 2090        velocity="1" />
 2091      <mimic
 2092        joint="left_joint1"
 2093        multiplier="-1"
 2094        offset="0" />
 2095    </joint>
 2096    <link
 2097      name="left_link4">
 2098      <inertial>
 2099        <origin
 2100          xyz="0.0281972854196394 0.0278445505366352 -0.00938623119932044"
 2101          rpy="0 0 0" />
 2102        <mass
 2103          value="0.0203237501202117" />
 2104        <inertia
 2105          ixx="8.44286661950155E-07"
 2106          ixy="-4.1869805912325E-07"
 2107          ixz="-2.15036110100873E-12"
 2108          iyy="4.90959334176622E-06"
 2109          iyz="2.50859839891789E-14"
 2110          izz="4.88890712917801E-06" />
 2111      </inertial>
 2112      <visual>
 2113        <origin
 2114          xyz="0 0 0"
 2115          rpy="0 0 0" />
 2116        <geometry>
 2117          <mesh
 2118            filename="meshes/left_link4.STL" />
 2119        </geometry>
 2120        <material
 2121          name="">
 2122          <color
 2123            rgba="0.2078 0.2078 0.2078 1" />
 2124        </material>
 2125      </visual>
 2126      <collision>
 2127        <origin
 2128          xyz="0 0 0"
 2129          rpy="0 0 0" />
 2130        <geometry>
 2131          <mesh
 2132            filename="meshes/left_link4.STL" />
 2133        </geometry>
 2134      </collision>
 2135    </link>
 2136    <joint
 2137      name="left_joint4"
 2138      type="revolute">
 2139      <origin
 2140        xyz="0.043182 -0.04579 0"
 2141        rpy="0 0 0" />
 2142      <parent
 2143        link="left_link2" />
 2144      <child
 2145        link="left_link4" />
 2146      <axis
 2147        xyz="0 0 -1" />
 2148      <limit
 2149        lower="0"
 2150        upper="0.925"
 2151        effort="100"
 2152        velocity="1" />
 2153      <mimic
 2154        joint="left_joint2"
 2155        multiplier="-1"
 2156        offset="0" />
 2157    </joint>
 2158    <link
 2159      name="left_link5">
 2160      <inertial>
 2161        <origin
 2162          xyz="0.0171977063474686 0.0220137207199803 -0.00935146125962831"
 2163          rpy="0 0 0" />
 2164        <mass
 2165          value="0.00905477894016241" />
 2166        <inertia
 2167          ixx="1.76482236516288E-06"
 2168          ixy="-1.09908418746098E-06"
 2169          ixz="-5.25688530562007E-15"
 2170          iyy="1.33793246136844E-06"
 2171          iyz="-2.51436712790506E-17"
 2172          izz="2.38165348606961E-06" />
 2173      </inertial>
 2174      <visual>
 2175        <origin
 2176          xyz="0 0 0"
 2177          rpy="0 0 0" />
 2178        <geometry>
 2179          <mesh
 2180            filename="meshes/left_link5.STL" />
 2181        </geometry>
 2182        <material
 2183          name="">
 2184          <color
 2185            rgba="0.2078 0.2078 0.2078 1" />
 2186        </material>
 2187      </visual>
 2188      <collision>
 2189        <origin
 2190          xyz="0 0 0"
 2191          rpy="0 0 0" />
 2192        <geometry>
 2193          <mesh
 2194            filename="meshes/left_link5.STL" />
 2195        </geometry>
 2196      </collision>
 2197    </link>
 2198    <joint
 2199      name="left_joint5"
 2200      type="revolute">
 2201      <origin
 2202        xyz="0.037516 0.019478 -0.055286"
 2203        rpy="0 -0.2618 0" />
 2204      <parent
 2205        link="left_JZ_base_link" />
 2206      <child
 2207        link="left_link5" />
 2208      <axis
 2209        xyz="0 0 -1" />
 2210      <limit
 2211        lower="0"
 2212        upper="0.925"
 2213        effort="100"
 2214        velocity="0" />
 2215      <mimic
 2216        joint="left_joint1"
 2217        multiplier="1"
 2218        offset="0" />
 2219    </joint>
 2220    <link
 2221      name="left_link6">
 2222      <inertial>
 2223        <origin
 2224          xyz="0.0171977063705079 -0.0220137207558635 -0.00935146123890655"
 2225          rpy="0 0 0" />
 2226        <mass
 2227          value="0.00905477890179401" />
 2228        <inertia
 2229          ixx="1.76482235928743E-06"
 2230          ixy="1.09908418412139E-06"
 2231          ixz="6.77470977871522E-15"
 2232          iyy="1.33793245801761E-06"
 2233          iyz="-2.13943787240014E-15"
 2234          izz="2.38165347850042E-06" />
 2235      </inertial>
 2236      <visual>
 2237        <origin
 2238          xyz="0 0 0"
 2239          rpy="0 0 0" />
 2240        <geometry>
 2241          <mesh
 2242            filename="meshes/left_link6.STL" />
 2243        </geometry>
 2244        <material
 2245          name="">
 2246          <color
 2247            rgba="0.2078 0.2078 0.2078 1" />
 2248        </material>
 2249      </visual>
 2250      <collision>
 2251        <origin
 2252          xyz="0 0 0"
 2253          rpy="0 0 0" />
 2254        <geometry>
 2255          <mesh
 2256            filename="meshes/left_link6.STL" />
 2257        </geometry>
 2258      </collision>
 2259    </link>
 2260    <joint
 2261      name="left_joint6"
 2262      type="revolute">
 2263      <origin
 2264        xyz="0.037516 -0.019556 -0.055286"
 2265        rpy="0 -0.2618 0" />
 2266      <parent
 2267        link="left_JZ_base_link" />
 2268      <child
 2269        link="left_link6" />
 2270      <axis
 2271        xyz="0 0 -1" />
 2272      <limit
 2273        lower="-0.925"
 2274        upper="0"
 2275        effort="100"
 2276        velocity="1" />
 2277      <mimic
 2278        joint="left_joint2"
 2279        multiplier="1"
 2280        offset="0" />
 2281    </joint>
 2282    <link
 2283      name="left_link_Flange">
 2284      <inertial>
 2285        <origin
 2286          xyz="0.00904036460093721 -9.03917189348789E-11 0.000393441133830726"
 2287          rpy="0 0 0" />
 2288        <mass
 2289          value="0.0139886523044545" />
 2290        <inertia
 2291          ixx="3.33382539864384E-06"
 2292          ixy="-2.60843892609458E-15"
 2293          ixz="-2.1563018545546E-08"
 2294          iyy="1.89789021267794E-06"
 2295          iyz="2.55399656626754E-14"
 2296          izz="1.97123755230916E-06" />
 2297      </inertial>
 2298      <visual>
 2299        <origin
 2300          xyz="0 0 0"
 2301          rpy="0 0 0" />
 2302        <geometry>
 2303          <mesh
 2304            filename="meshes/left_link_Flange.STL" />
 2305        </geometry>
 2306        <material
 2307          name="">
 2308          <color
 2309            rgba="0.2078 0.2078 0.2078 1" />
 2310        </material>
 2311      </visual>
 2312      <collision>
 2313        <origin
 2314          xyz="0 0 0"
 2315          rpy="0 0 0" />
 2316        <geometry>
 2317          <mesh
 2318            filename="meshes/left_link_Flange.STL" />
 2319        </geometry>
 2320      </collision>
 2321    </link>
 2322    <joint
 2323      name="left_joint_Flange"
 2324      type="fixed">
 2325      <origin
 2326        xyz="-0.067889 -3.8794E-05 -0.097619"
 2327        rpy="0 -0.2618 0" />
 2328      <parent
 2329        link="left_JZ_base_link" />
 2330      <child
 2331        link="left_link_Flange" />
 2332      <axis
 2333        xyz="0 0 0" />
 2334    </joint>
 2335  
 2336  
 2337  
 2338  
 2339  
 2340  
 2341  <link
 2342      name="right_JZ_base_link">
 2343      <inertial>
 2344        <origin
 2345          xyz="-0.00473369666263078 0.000235956784116321 -0.0608228433401642"
 2346          rpy="0 0 0" />
 2347        <mass
 2348          value="0.149856577681617" />
 2349        <inertia
 2350          ixx="0.00018830674510593"
 2351          ixy="-6.78422090666385E-08"
 2352          ixz="-1.96182253543102E-05"
 2353          iyy="0.000106763841779269"
 2354          iyz="1.81634805776435E-07"
 2355          izz="0.000171533715802352" />
 2356      </inertial>
 2357      <visual>
 2358        <origin
 2359          xyz="0 0 0"
 2360          rpy="0 0 0" />
 2361        <geometry>
 2362          <mesh
 2363            filename="meshes/right_JZ_base_link.STL" />
 2364        </geometry>
 2365        <material
 2366          name="">
 2367          <color
 2368            rgba="0.2078 0.2078 0.2078 1" />
 2369        </material>
 2370      </visual>
 2371      <collision>
 2372        <origin
 2373          xyz="0 0 0"
 2374          rpy="0 0 0" />
 2375        <geometry>
 2376          <mesh
 2377            filename="meshes/right_JZ_base_link.STL" />
 2378        </geometry>
 2379      </collision>
 2380    </link>
 2381  <joint
 2382      name="right_base_joint"
 2383      type="fixed">
 2384      <origin
 2385        xyz="0.076 -0.1585 0"
 2386        rpy="-1.5708 0 -1.8326" />
 2387      <parent
 2388        link="right_wrist_roll_link" />
 2389      <child
 2390        link="right_JZ_base_link" />
 2391      <axis
 2392        xyz="0 0 0" />
 2393    </joint>
 2394  
 2395  
 2396    <link
 2397      name="right_link1">
 2398      <inertial>
 2399        <origin
 2400          xyz="0.0115012193603452 0.0137058307430064 -0.00861235542549358"
 2401          rpy="0 0 0" />
 2402        <mass
 2403          value="0.02093495331508" />
 2404        <inertia
 2405          ixx="6.73989068995237E-06"
 2406          ixy="-3.95839022559359E-06"
 2407          ixz="2.01490719917717E-07"
 2408          iyy="5.2567343731997E-06"
 2409          iyz="3.13955918088435E-07"
 2410          izz="1.15095149501083E-05" />
 2411      </inertial>
 2412      <visual>
 2413        <origin
 2414          xyz="0 0 0"
 2415          rpy="0 0 0" />
 2416        <geometry>
 2417          <mesh
 2418            filename="meshes/right_link1.STL" />
 2419        </geometry>
 2420        <material
 2421          name="">
 2422          <color
 2423            rgba="0.2078 0.2078 0.2078 1" />
 2424        </material>
 2425      </visual>
 2426      <collision>
 2427        <origin
 2428          xyz="0 0 0"
 2429          rpy="0 0 0" />
 2430        <geometry>
 2431          <mesh
 2432            filename="meshes/right_link1.STL" />
 2433        </geometry>
 2434      </collision>
 2435    </link>
 2436    <joint
 2437      name="right_joint1"
 2438      type="revolute">
 2439      <origin
 2440        xyz="0.022786 0.042961 -0.059233"
 2441        rpy="0 -0.2618 0" />
 2442      <parent
 2443        link="right_JZ_base_link" />
 2444      <child
 2445        link="right_link1" />
 2446      <axis
 2447        xyz="0 0 -1" />
 2448      <limit
 2449        lower="0"
 2450        upper="0.925"
 2451        effort="100"
 2452        velocity="1" />
 2453    </joint>
 2454    <link
 2455      name="right_link3">
 2456      <inertial>
 2457        <origin
 2458          xyz="0.0281972854196237 -0.0278445505366139 -0.00938621959400143"
 2459          rpy="0 0 0" />
 2460        <mass
 2461          value="0.0203237501202117" />
 2462        <inertia
 2463          ixx="8.44286661949908E-07"
 2464          ixy="4.18698059122221E-07"
 2465          ixz="2.15036107726852E-12"
 2466          iyy="4.90959334176647E-06"
 2467          iyz="2.50859869970747E-14"
 2468          izz="4.88890712917801E-06" />
 2469      </inertial>
 2470      <visual>
 2471        <origin
 2472          xyz="0 0 0"
 2473          rpy="0 0 0" />
 2474        <geometry>
 2475          <mesh
 2476            filename="meshes/right_link3.STL" />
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
 2490            filename="meshes/right_link3.STL" />
 2491        </geometry>
 2492      </collision>
 2493    </link>
 2494    <joint
 2495      name="right_joint3"
 2496      type="revolute">
 2497      <origin
 2498        xyz="0.043182 0.04579 0"
 2499        rpy="0 0 0" />
 2500      <parent
 2501        link="right_link1" />
 2502      <child
 2503        link="right_link3" />
 2504      <axis
 2505        xyz="0 0 -1" />
 2506      <limit
 2507        lower="-0.925"
 2508        upper="0"
 2509        effort="100"
 2510        velocity="1" />
 2511      <mimic
 2512        joint="right_joint1"
 2513        multiplier="-1"
 2514        offset="0" />
 2515    </joint>
 2516    <link
 2517      name="right_link2">
 2518      <inertial>
 2519        <origin
 2520          xyz="0.0105744231181954 -0.0122453518603421 -0.0114433659540572"
 2521          rpy="0 0 0" />
 2522        <mass
 2523          value="0.0316631540861347" />
 2524        <inertia
 2525          ixx="1.05927284042654E-05"
 2526          ixy="6.10689347695809E-06"
 2527          ixz="1.97264023531489E-07"
 2528          iyy="8.10377382222261E-06"
 2529          iyz="-3.18047314667756E-07"
 2530          izz="1.8172684743536E-05" />
 2531      </inertial>
 2532      <visual>
 2533        <origin
 2534          xyz="0 0 0"
 2535          rpy="0 0 0" />
 2536        <geometry>
 2537          <mesh
 2538            filename="meshes/right_link2.STL" />
 2539        </geometry>
 2540        <material
 2541          name="">
 2542          <color
 2543            rgba="0.2078 0.2078 0.2078 1" />
 2544        </material>
 2545      </visual>
 2546      <collision>
 2547        <origin
 2548          xyz="0 0 0"
 2549          rpy="0 0 0" />
 2550        <geometry>
 2551          <mesh
 2552            filename="meshes/right_link2.STL" />
 2553        </geometry>
 2554      </collision>
 2555    </link>
 2556    <joint
 2557      name="right_joint2"
 2558      type="revolute">
 2559      <origin
 2560        xyz="0.022786 -0.043039 -0.059233"
 2561        rpy="0 -0.2618 0" />
 2562      <parent
 2563        link="right_JZ_base_link" />
 2564      <child
 2565        link="right_link2" />
 2566      <axis
 2567        xyz="0 0 -1" />
 2568      <limit
 2569        lower="-0.925"
 2570        upper="0"
 2571        effort="100"
 2572        velocity="1" />
 2573      <mimic
 2574        joint="right_joint1"
 2575        multiplier="-1"
 2576        offset="0" />
 2577    </joint>
 2578    <link
 2579      name="right_link4">
 2580      <inertial>
 2581        <origin
 2582          xyz="0.0281972854196394 0.0278445505366352 -0.00938623119932044"
 2583          rpy="0 0 0" />
 2584        <mass
 2585          value="0.0203237501202117" />
 2586        <inertia
 2587          ixx="8.44286661950155E-07"
 2588          ixy="-4.1869805912325E-07"
 2589          ixz="-2.15036110100873E-12"
 2590          iyy="4.90959334176622E-06"
 2591          iyz="2.50859839891789E-14"
 2592          izz="4.88890712917801E-06" />
 2593      </inertial>
 2594      <visual>
 2595        <origin
 2596          xyz="0 0 0"
 2597          rpy="0 0 0" />
 2598        <geometry>
 2599          <mesh
 2600            filename="meshes/right_link4.STL" />
 2601        </geometry>
 2602        <material
 2603          name="">
 2604          <color
 2605            rgba="0.2078 0.2078 0.2078 1" />
 2606        </material>
 2607      </visual>
 2608      <collision>
 2609        <origin
 2610          xyz="0 0 0"
 2611          rpy="0 0 0" />
 2612        <geometry>
 2613          <mesh
 2614            filename="meshes/right_link4.STL" />
 2615        </geometry>
 2616      </collision>
 2617    </link>
 2618    <joint
 2619      name="right_joint4"
 2620      type="revolute">
 2621      <origin
 2622        xyz="0.043182 -0.04579 0"
 2623        rpy="0 0 0" />
 2624      <parent
 2625        link="right_link2" />
 2626      <child
 2627        link="right_link4" />
 2628      <axis
 2629        xyz="0 0 -1" />
 2630      <limit
 2631        lower="0"
 2632        upper="0.925"
 2633        effort="100"
 2634        velocity="1" />
 2635      <mimic
 2636        joint="right_joint2"
 2637        multiplier="-1"
 2638        offset="0" />
 2639    </joint>
 2640    <link
 2641      name="right_link5">
 2642      <inertial>
 2643        <origin
 2644          xyz="0.0171977063474686 0.0220137207199803 -0.00935146125962831"
 2645          rpy="0 0 0" />
 2646        <mass
 2647          value="0.00905477894016241" />
 2648        <inertia
 2649          ixx="1.76482236516288E-06"
 2650          ixy="-1.09908418746098E-06"
 2651          ixz="-5.25688530562007E-15"
 2652          iyy="1.33793246136844E-06"
 2653          iyz="-2.51436712790506E-17"
 2654          izz="2.38165348606961E-06" />
 2655      </inertial>
 2656      <visual>
 2657        <origin
 2658          xyz="0 0 0"
 2659          rpy="0 0 0" />
 2660        <geometry>
 2661          <mesh
 2662            filename="meshes/right_link5.STL" />
 2663        </geometry>
 2664        <material
 2665          name="">
 2666          <color
 2667            rgba="0.2078 0.2078 0.2078 1" />
 2668        </material>
 2669      </visual>
 2670      <collision>
 2671        <origin
 2672          xyz="0 0 0"
 2673          rpy="0 0 0" />
 2674        <geometry>
 2675          <mesh
 2676            filename="meshes/right_link5.STL" />
 2677        </geometry>
 2678      </collision>
 2679    </link>
 2680    <joint
 2681      name="right_joint5"
 2682      type="revolute">
 2683      <origin
 2684        xyz="0.037516 0.019478 -0.055286"
 2685        rpy="0 -0.2618 0" />
 2686      <parent
 2687        link="right_JZ_base_link" />
 2688      <child
 2689        link="right_link5" />
 2690      <axis
 2691        xyz="0 0 -1" />
 2692      <limit
 2693        lower="0"
 2694        upper="0.925"
 2695        effort="100"
 2696        velocity="0" />
 2697      <mimic
 2698        joint="right_joint1"
 2699        multiplier="1"
 2700        offset="0" />
 2701    </joint>
 2702    <link
 2703      name="right_link6">
 2704      <inertial>
 2705        <origin
 2706          xyz="0.0171977063705079 -0.0220137207558635 -0.00935146123890655"
 2707          rpy="0 0 0" />
 2708        <mass
 2709          value="0.00905477890179401" />
 2710        <inertia
 2711          ixx="1.76482235928743E-06"
 2712          ixy="1.09908418412139E-06"
 2713          ixz="6.77470977871522E-15"
 2714          iyy="1.33793245801761E-06"
 2715          iyz="-2.13943787240014E-15"
 2716          izz="2.38165347850042E-06" />
 2717      </inertial>
 2718      <visual>
 2719        <origin
 2720          xyz="0 0 0"
 2721          rpy="0 0 0" />
 2722        <geometry>
 2723          <mesh
 2724            filename="meshes/right_link6.STL" />
 2725        </geometry>
 2726        <material
 2727          name="">
 2728          <color
 2729            rgba="0.2078 0.2078 0.2078 1" />
 2730        </material>
 2731      </visual>
 2732      <collision>
 2733        <origin
 2734          xyz="0 0 0"
 2735          rpy="0 0 0" />
 2736        <geometry>
 2737          <mesh
 2738            filename="meshes/right_link6.STL" />
 2739        </geometry>
 2740      </collision>
 2741    </link>
 2742    <joint
 2743      name="right_joint6"
 2744      type="revolute">
 2745      <origin
 2746        xyz="0.037516 -0.019556 -0.055286"
 2747        rpy="0 -0.2618 0" />
 2748      <parent
 2749        link="right_JZ_base_link" />
 2750      <child
 2751        link="right_link6" />
 2752      <axis
 2753        xyz="0 0 -1" />
 2754      <limit
 2755        lower="-0.925"
 2756        upper="0"
 2757        effort="100"
 2758        velocity="1" />
 2759      <mimic
 2760        joint="right_joint2"
 2761        multiplier="1"
 2762        offset="0" />
 2763    </joint>
 2764    <link
 2765      name="right_link_Flange">
 2766      <inertial>
 2767        <origin
 2768          xyz="0.00904036460093721 -9.03917189348789E-11 0.000393441133830726"
 2769          rpy="0 0 0" />
 2770        <mass
 2771          value="0.0139886523044545" />
 2772        <inertia
 2773          ixx="3.33382539864384E-06"
 2774          ixy="-2.60843892609458E-15"
 2775          ixz="-2.1563018545546E-08"
 2776          iyy="1.89789021267794E-06"
 2777          iyz="2.55399656626754E-14"
 2778          izz="1.97123755230916E-06" />
 2779      </inertial>
 2780      <visual>
 2781        <origin
 2782          xyz="0 0 0"
 2783          rpy="0 0 0" />
 2784        <geometry>
 2785          <mesh
 2786            filename="meshes/right_link_Flange.STL" />
 2787        </geometry>
 2788        <material
 2789          name="">
 2790          <color
 2791            rgba="0.2078 0.2078 0.2078 1" />
 2792        </material>
 2793      </visual>
 2794      <collision>
 2795        <origin
 2796          xyz="0 0 0"
 2797          rpy="0 0 0" />
 2798        <geometry>
 2799          <mesh
 2800            filename="meshes/right_link_Flange.STL" />
 2801        </geometry>
 2802      </collision>
 2803    </link>
 2804    <joint
 2805      name="right_joint_Flange"
 2806      type="fixed">
 2807      <origin
 2808        xyz="-0.067889 -3.8794E-05 -0.097619"
 2809        rpy="0 -0.2618 0" />
 2810      <parent
 2811        link="right_JZ_base_link" />
 2812      <child
 2813        link="right_link_Flange" />
 2814      <axis
 2815        xyz="0 0 0" />
 2816    </joint>
 2817  
 2818  
 2819    <link name="head_booster_stereo_rgb_link" />
 2820    <joint name="head_booster_stereo_rgb_joint" type="fixed">
 2821      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" />
 2822      <parent link="head_pitch_link" />
 2823      <child link="head_booster_stereo_rgb_link" />
 2824    </joint>
 2825  
 2826    <link name="waist_booster_stereo_rgb_link" />
 2827    <joint name="waist_booster_stereo_rgb_joint" type="fixed">
 2828      <origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" />
 2829      <parent link="trunk" />
 2830      <child link="waist_booster_stereo_rgb_link" />
 2831    </joint>
 2832  
 2833  </robot>
 2834  
 2835  
 2836  
 2837  
 2838  
 2839  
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
| 1850 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1851 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1852 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1853 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1854 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1855 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1856 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1857 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1858 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1859 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1860 | name="left_JZ_base_link"&gt; | Configuration field | Sets name to "left_JZ_base_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1861 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1862 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1863 | xyz="-0.00473369666263078 0.000235956784116321 -0.0608228433401642" | Configuration field | Sets xyz to "-0.00473369666263078 0.000235956784116321 -0.0608228433401642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1864 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1865 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1866 | value="0.149856577681617" /&gt; | Configuration field | Sets value to "0.149856577681617" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1867 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1868 | ixx="0.00018830674510593" | Configuration field | Sets ixx to "0.00018830674510593". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1869 | ixy="-6.78422090666385E-08" | Configuration field | Sets ixy to "-6.78422090666385E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1870 | ixz="-1.96182253543102E-05" | Configuration field | Sets ixz to "-1.96182253543102E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1871 | iyy="0.000106763841779269" | Configuration field | Sets iyy to "0.000106763841779269". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1872 | iyz="1.81634805776435E-07" | Configuration field | Sets iyz to "1.81634805776435E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1873 | izz="0.000171533715802352" /&gt; | Configuration field | Sets izz to "0.000171533715802352" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1874 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1875 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1876 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1877 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1878 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1879 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1880 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1881 | filename="meshes/left_JZ_base_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_JZ_base_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1882 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1883 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1884 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1885 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1886 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1887 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1888 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1889 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1890 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1891 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1892 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1893 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1894 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1895 | filename="meshes/left_JZ_base_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_JZ_base_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1896 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1897 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1898 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1899 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1900 | name="left_base_joint" | Configuration field | Sets name to "left_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1901 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1902 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1903 | xyz="0.076 0.1585 0" | Configuration field | Sets xyz to "0.076 0.1585 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1904 | rpy="1.5708 0 1.8326" /&gt; | Configuration field | Sets rpy to "1.5708 0 1.8326" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1905 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1906 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1907 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1908 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1909 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1910 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1911 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1912 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1913 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1914 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1915 | name="left_link1"&gt; | Configuration field | Sets name to "left_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1916 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1917 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1918 | xyz="0.0115012193603452 0.0137058307430064 -0.00861235542549358" | Configuration field | Sets xyz to "0.0115012193603452 0.0137058307430064 -0.00861235542549358". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1919 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1920 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1921 | value="0.02093495331508" /&gt; | Configuration field | Sets value to "0.02093495331508" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1922 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1923 | ixx="6.73989068995237E-06" | Configuration field | Sets ixx to "6.73989068995237E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1924 | ixy="-3.95839022559359E-06" | Configuration field | Sets ixy to "-3.95839022559359E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1925 | ixz="2.01490719917717E-07" | Configuration field | Sets ixz to "2.01490719917717E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1926 | iyy="5.2567343731997E-06" | Configuration field | Sets iyy to "5.2567343731997E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1927 | iyz="3.13955918088435E-07" | Configuration field | Sets iyz to "3.13955918088435E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1928 | izz="1.15095149501083E-05" /&gt; | Configuration field | Sets izz to "1.15095149501083E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1929 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1930 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1931 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1932 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1933 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1934 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1935 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1936 | filename="meshes/left_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1937 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1938 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1939 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1940 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1941 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1942 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1943 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1944 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1945 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1946 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1947 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1948 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1949 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1950 | filename="meshes/left_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1951 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1952 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1953 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1954 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1955 | name="left_joint1" | Configuration field | Sets name to "left_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1956 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1957 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1958 | xyz="0.022786 0.042961 -0.059233" | Configuration field | Sets xyz to "0.022786 0.042961 -0.059233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1959 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1960 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1961 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1962 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1963 | link="left_link1" /&gt; | Configuration field | Sets link to "left_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1964 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1965 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1966 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 1967 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1968 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1969 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1970 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1971 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1972 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1973 | name="left_link3"&gt; | Configuration field | Sets name to "left_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1974 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1975 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1976 | xyz="0.0281972854196237 -0.0278445505366139 -0.00938621959400143" | Configuration field | Sets xyz to "0.0281972854196237 -0.0278445505366139 -0.00938621959400143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1977 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1978 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1979 | value="0.0203237501202117" /&gt; | Configuration field | Sets value to "0.0203237501202117" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1980 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1981 | ixx="8.44286661949908E-07" | Configuration field | Sets ixx to "8.44286661949908E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1982 | ixy="4.18698059122221E-07" | Configuration field | Sets ixy to "4.18698059122221E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1983 | ixz="2.15036107726852E-12" | Configuration field | Sets ixz to "2.15036107726852E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1984 | iyy="4.90959334176647E-06" | Configuration field | Sets iyy to "4.90959334176647E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1985 | iyz="2.50859869970747E-14" | Configuration field | Sets iyz to "2.50859869970747E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1986 | izz="4.88890712917801E-06" /&gt; | Configuration field | Sets izz to "4.88890712917801E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1987 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1988 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1989 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1990 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1991 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1992 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1993 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1994 | filename="meshes/left_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1995 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1996 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1997 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1998 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1999 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2000 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2001 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2002 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2003 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2004 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2005 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2006 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2007 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2008 | filename="meshes/left_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2009 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2010 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2011 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2012 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2013 | name="left_joint3" | Configuration field | Sets name to "left_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2014 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2015 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2016 | xyz="0.043182 0.04579 0" | Configuration field | Sets xyz to "0.043182 0.04579 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2017 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2018 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2019 | link="left_link1" /&gt; | Configuration field | Sets link to "left_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2020 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2021 | link="left_link3" /&gt; | Configuration field | Sets link to "left_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2022 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2023 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2024 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2025 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2026 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2027 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2028 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2029 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2030 | joint="left_joint1" | Configuration field | Sets joint to "left_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2031 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2032 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2033 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2034 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2035 | name="left_link2"&gt; | Configuration field | Sets name to "left_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2036 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2037 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2038 | xyz="0.0105744231181954 -0.0122453518603421 -0.0114433659540572" | Configuration field | Sets xyz to "0.0105744231181954 -0.0122453518603421 -0.0114433659540572". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2039 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2040 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2041 | value="0.0316631540861347" /&gt; | Configuration field | Sets value to "0.0316631540861347" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2042 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2043 | ixx="1.05927284042654E-05" | Configuration field | Sets ixx to "1.05927284042654E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2044 | ixy="6.10689347695809E-06" | Configuration field | Sets ixy to "6.10689347695809E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2045 | ixz="1.97264023531489E-07" | Configuration field | Sets ixz to "1.97264023531489E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2046 | iyy="8.10377382222261E-06" | Configuration field | Sets iyy to "8.10377382222261E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2047 | iyz="-3.18047314667756E-07" | Configuration field | Sets iyz to "-3.18047314667756E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2048 | izz="1.8172684743536E-05" /&gt; | Configuration field | Sets izz to "1.8172684743536E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2049 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2050 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2051 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2052 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2053 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2054 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2055 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2056 | filename="meshes/left_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2057 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2058 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2059 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2060 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2061 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2062 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2063 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2064 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2065 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2066 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2067 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2068 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2069 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2070 | filename="meshes/left_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2071 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2072 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2073 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2074 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2075 | name="left_joint2" | Configuration field | Sets name to "left_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2076 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2077 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2078 | xyz="0.022786 -0.043039 -0.059233" | Configuration field | Sets xyz to "0.022786 -0.043039 -0.059233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2079 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2080 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2081 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2082 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2083 | link="left_link2" /&gt; | Configuration field | Sets link to "left_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2084 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2085 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2086 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2087 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2088 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2089 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2090 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2091 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2092 | joint="left_joint1" | Configuration field | Sets joint to "left_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2093 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2094 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2095 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2096 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2097 | name="left_link4"&gt; | Configuration field | Sets name to "left_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2098 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2099 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2100 | xyz="0.0281972854196394 0.0278445505366352 -0.00938623119932044" | Configuration field | Sets xyz to "0.0281972854196394 0.0278445505366352 -0.00938623119932044". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2101 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2102 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2103 | value="0.0203237501202117" /&gt; | Configuration field | Sets value to "0.0203237501202117" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2104 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2105 | ixx="8.44286661950155E-07" | Configuration field | Sets ixx to "8.44286661950155E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2106 | ixy="-4.1869805912325E-07" | Configuration field | Sets ixy to "-4.1869805912325E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2107 | ixz="-2.15036110100873E-12" | Configuration field | Sets ixz to "-2.15036110100873E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2108 | iyy="4.90959334176622E-06" | Configuration field | Sets iyy to "4.90959334176622E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2109 | iyz="2.50859839891789E-14" | Configuration field | Sets iyz to "2.50859839891789E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2110 | izz="4.88890712917801E-06" /&gt; | Configuration field | Sets izz to "4.88890712917801E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2111 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2112 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2113 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2114 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2115 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2116 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2117 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2118 | filename="meshes/left_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2119 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2120 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2121 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2122 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2123 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2124 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2125 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2126 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2127 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2128 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2129 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2130 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2131 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2132 | filename="meshes/left_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2133 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2134 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2135 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2136 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2137 | name="left_joint4" | Configuration field | Sets name to "left_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2138 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2139 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2140 | xyz="0.043182 -0.04579 0" | Configuration field | Sets xyz to "0.043182 -0.04579 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2141 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2142 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2143 | link="left_link2" /&gt; | Configuration field | Sets link to "left_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2144 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2145 | link="left_link4" /&gt; | Configuration field | Sets link to "left_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2146 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2147 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2148 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2149 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2150 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2151 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2152 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2153 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2154 | joint="left_joint2" | Configuration field | Sets joint to "left_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2155 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2156 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2157 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2158 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2159 | name="left_link5"&gt; | Configuration field | Sets name to "left_link5"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2160 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2161 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2162 | xyz="0.0171977063474686 0.0220137207199803 -0.00935146125962831" | Configuration field | Sets xyz to "0.0171977063474686 0.0220137207199803 -0.00935146125962831". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2163 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2164 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2165 | value="0.00905477894016241" /&gt; | Configuration field | Sets value to "0.00905477894016241" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2166 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2167 | ixx="1.76482236516288E-06" | Configuration field | Sets ixx to "1.76482236516288E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2168 | ixy="-1.09908418746098E-06" | Configuration field | Sets ixy to "-1.09908418746098E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2169 | ixz="-5.25688530562007E-15" | Configuration field | Sets ixz to "-5.25688530562007E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2170 | iyy="1.33793246136844E-06" | Configuration field | Sets iyy to "1.33793246136844E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2171 | iyz="-2.51436712790506E-17" | Configuration field | Sets iyz to "-2.51436712790506E-17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2172 | izz="2.38165348606961E-06" /&gt; | Configuration field | Sets izz to "2.38165348606961E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2173 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2174 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2175 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2176 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2177 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2178 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2179 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2180 | filename="meshes/left_link5.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2181 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2182 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2183 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2184 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2185 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2186 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2187 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2188 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2189 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2190 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2191 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2192 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2193 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2194 | filename="meshes/left_link5.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2195 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2196 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2197 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2198 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2199 | name="left_joint5" | Configuration field | Sets name to "left_joint5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2200 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2201 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2202 | xyz="0.037516 0.019478 -0.055286" | Configuration field | Sets xyz to "0.037516 0.019478 -0.055286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2203 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2204 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2205 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2206 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2207 | link="left_link5" /&gt; | Configuration field | Sets link to "left_link5" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2208 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2209 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2210 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2211 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2212 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2213 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2214 | velocity="0" /&gt; | Configuration field | Sets velocity to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2215 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2216 | joint="left_joint1" | Configuration field | Sets joint to "left_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2217 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2218 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2219 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2220 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2221 | name="left_link6"&gt; | Configuration field | Sets name to "left_link6"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2222 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2223 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2224 | xyz="0.0171977063705079 -0.0220137207558635 -0.00935146123890655" | Configuration field | Sets xyz to "0.0171977063705079 -0.0220137207558635 -0.00935146123890655". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2225 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2226 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2227 | value="0.00905477890179401" /&gt; | Configuration field | Sets value to "0.00905477890179401" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2228 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2229 | ixx="1.76482235928743E-06" | Configuration field | Sets ixx to "1.76482235928743E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2230 | ixy="1.09908418412139E-06" | Configuration field | Sets ixy to "1.09908418412139E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2231 | ixz="6.77470977871522E-15" | Configuration field | Sets ixz to "6.77470977871522E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2232 | iyy="1.33793245801761E-06" | Configuration field | Sets iyy to "1.33793245801761E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2233 | iyz="-2.13943787240014E-15" | Configuration field | Sets iyz to "-2.13943787240014E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2234 | izz="2.38165347850042E-06" /&gt; | Configuration field | Sets izz to "2.38165347850042E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2235 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2236 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2237 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2238 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2239 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2240 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2241 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2242 | filename="meshes/left_link6.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2243 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2244 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2245 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2246 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2247 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2248 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2249 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2250 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2251 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2252 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2253 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2254 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2255 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2256 | filename="meshes/left_link6.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2257 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2258 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2259 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2260 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2261 | name="left_joint6" | Configuration field | Sets name to "left_joint6". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2262 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2263 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2264 | xyz="0.037516 -0.019556 -0.055286" | Configuration field | Sets xyz to "0.037516 -0.019556 -0.055286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2265 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2266 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2267 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2268 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2269 | link="left_link6" /&gt; | Configuration field | Sets link to "left_link6" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2270 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2271 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2272 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2273 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2274 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2275 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2276 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2277 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2278 | joint="left_joint2" | Configuration field | Sets joint to "left_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2279 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2280 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2281 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2282 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2283 | name="left_link_Flange"&gt; | Configuration field | Sets name to "left_link_Flange"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2284 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2285 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2286 | xyz="0.00904036460093721 -9.03917189348789E-11 0.000393441133830726" | Configuration field | Sets xyz to "0.00904036460093721 -9.03917189348789E-11 0.000393441133830726". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2287 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2288 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2289 | value="0.0139886523044545" /&gt; | Configuration field | Sets value to "0.0139886523044545" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2290 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2291 | ixx="3.33382539864384E-06" | Configuration field | Sets ixx to "3.33382539864384E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2292 | ixy="-2.60843892609458E-15" | Configuration field | Sets ixy to "-2.60843892609458E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2293 | ixz="-2.1563018545546E-08" | Configuration field | Sets ixz to "-2.1563018545546E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2294 | iyy="1.89789021267794E-06" | Configuration field | Sets iyy to "1.89789021267794E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2295 | iyz="2.55399656626754E-14" | Configuration field | Sets iyz to "2.55399656626754E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2296 | izz="1.97123755230916E-06" /&gt; | Configuration field | Sets izz to "1.97123755230916E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2297 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2298 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2299 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2300 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2301 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2302 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2303 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2304 | filename="meshes/left_link_Flange.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link_Flange.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2305 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2306 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2307 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2308 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2309 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2310 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2311 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2312 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2313 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2314 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2315 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2316 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2317 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2318 | filename="meshes/left_link_Flange.STL" /&gt; | Configuration field | Sets filename to "meshes/left_link_Flange.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2319 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2320 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2321 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2322 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2323 | name="left_joint_Flange" | Configuration field | Sets name to "left_joint_Flange". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2324 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2325 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2326 | xyz="-0.067889 -3.8794E-05 -0.097619" | Configuration field | Sets xyz to "-0.067889 -3.8794E-05 -0.097619". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2327 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2328 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2329 | link="left_JZ_base_link" /&gt; | Configuration field | Sets link to "left_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2330 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2331 | link="left_link_Flange" /&gt; | Configuration field | Sets link to "left_link_Flange" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2332 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2333 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2334 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2341 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2342 | name="right_JZ_base_link"&gt; | Configuration field | Sets name to "right_JZ_base_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2343 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2344 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2345 | xyz="-0.00473369666263078 0.000235956784116321 -0.0608228433401642" | Configuration field | Sets xyz to "-0.00473369666263078 0.000235956784116321 -0.0608228433401642". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2346 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2347 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2348 | value="0.149856577681617" /&gt; | Configuration field | Sets value to "0.149856577681617" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2349 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2350 | ixx="0.00018830674510593" | Configuration field | Sets ixx to "0.00018830674510593". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2351 | ixy="-6.78422090666385E-08" | Configuration field | Sets ixy to "-6.78422090666385E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2352 | ixz="-1.96182253543102E-05" | Configuration field | Sets ixz to "-1.96182253543102E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2353 | iyy="0.000106763841779269" | Configuration field | Sets iyy to "0.000106763841779269". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2354 | iyz="1.81634805776435E-07" | Configuration field | Sets iyz to "1.81634805776435E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2355 | izz="0.000171533715802352" /&gt; | Configuration field | Sets izz to "0.000171533715802352" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2356 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2357 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2358 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2359 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2360 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2361 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2362 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2363 | filename="meshes/right_JZ_base_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_JZ_base_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2364 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2365 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2366 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2367 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2368 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2369 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2370 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2371 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2372 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2373 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2374 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2375 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2376 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2377 | filename="meshes/right_JZ_base_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_JZ_base_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2378 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2379 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2380 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2381 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2382 | name="right_base_joint" | Configuration field | Sets name to "right_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2383 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2384 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2385 | xyz="0.076 -0.1585 0" | Configuration field | Sets xyz to "0.076 -0.1585 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2386 | rpy="-1.5708 0 -1.8326" /&gt; | Configuration field | Sets rpy to "-1.5708 0 -1.8326" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2387 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2388 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2389 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2390 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2391 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2392 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2393 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2396 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2397 | name="right_link1"&gt; | Configuration field | Sets name to "right_link1"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2398 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2399 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2400 | xyz="0.0115012193603452 0.0137058307430064 -0.00861235542549358" | Configuration field | Sets xyz to "0.0115012193603452 0.0137058307430064 -0.00861235542549358". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2401 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2402 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2403 | value="0.02093495331508" /&gt; | Configuration field | Sets value to "0.02093495331508" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2404 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2405 | ixx="6.73989068995237E-06" | Configuration field | Sets ixx to "6.73989068995237E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2406 | ixy="-3.95839022559359E-06" | Configuration field | Sets ixy to "-3.95839022559359E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2407 | ixz="2.01490719917717E-07" | Configuration field | Sets ixz to "2.01490719917717E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2408 | iyy="5.2567343731997E-06" | Configuration field | Sets iyy to "5.2567343731997E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2409 | iyz="3.13955918088435E-07" | Configuration field | Sets iyz to "3.13955918088435E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2410 | izz="1.15095149501083E-05" /&gt; | Configuration field | Sets izz to "1.15095149501083E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2411 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2412 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2413 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2414 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2415 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2416 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2417 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2418 | filename="meshes/right_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2419 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2420 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2421 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2422 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2423 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2424 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2425 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2426 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2427 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2428 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2429 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2430 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2431 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2432 | filename="meshes/right_link1.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link1.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2433 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2434 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2435 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2436 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2437 | name="right_joint1" | Configuration field | Sets name to "right_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2438 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2439 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2440 | xyz="0.022786 0.042961 -0.059233" | Configuration field | Sets xyz to "0.022786 0.042961 -0.059233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2441 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2442 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2443 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2444 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2445 | link="right_link1" /&gt; | Configuration field | Sets link to "right_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2446 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2447 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2448 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2449 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2450 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2451 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2452 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2453 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2454 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2455 | name="right_link3"&gt; | Configuration field | Sets name to "right_link3"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2456 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2457 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2458 | xyz="0.0281972854196237 -0.0278445505366139 -0.00938621959400143" | Configuration field | Sets xyz to "0.0281972854196237 -0.0278445505366139 -0.00938621959400143". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2459 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2460 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2461 | value="0.0203237501202117" /&gt; | Configuration field | Sets value to "0.0203237501202117" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2462 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2463 | ixx="8.44286661949908E-07" | Configuration field | Sets ixx to "8.44286661949908E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2464 | ixy="4.18698059122221E-07" | Configuration field | Sets ixy to "4.18698059122221E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2465 | ixz="2.15036107726852E-12" | Configuration field | Sets ixz to "2.15036107726852E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2466 | iyy="4.90959334176647E-06" | Configuration field | Sets iyy to "4.90959334176647E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2467 | iyz="2.50859869970747E-14" | Configuration field | Sets iyz to "2.50859869970747E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2468 | izz="4.88890712917801E-06" /&gt; | Configuration field | Sets izz to "4.88890712917801E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2469 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2470 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2471 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2472 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2473 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2474 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2475 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2476 | filename="meshes/right_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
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
| 2490 | filename="meshes/right_link3.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link3.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2491 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2492 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2493 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2494 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2495 | name="right_joint3" | Configuration field | Sets name to "right_joint3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2496 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2497 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2498 | xyz="0.043182 0.04579 0" | Configuration field | Sets xyz to "0.043182 0.04579 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2499 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2500 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2501 | link="right_link1" /&gt; | Configuration field | Sets link to "right_link1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2502 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2503 | link="right_link3" /&gt; | Configuration field | Sets link to "right_link3" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2504 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2505 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2506 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2507 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2508 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2509 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2510 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2511 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2512 | joint="right_joint1" | Configuration field | Sets joint to "right_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2513 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2514 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2515 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2516 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2517 | name="right_link2"&gt; | Configuration field | Sets name to "right_link2"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2518 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2519 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2520 | xyz="0.0105744231181954 -0.0122453518603421 -0.0114433659540572" | Configuration field | Sets xyz to "0.0105744231181954 -0.0122453518603421 -0.0114433659540572". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2521 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2522 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2523 | value="0.0316631540861347" /&gt; | Configuration field | Sets value to "0.0316631540861347" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2524 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2525 | ixx="1.05927284042654E-05" | Configuration field | Sets ixx to "1.05927284042654E-05". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2526 | ixy="6.10689347695809E-06" | Configuration field | Sets ixy to "6.10689347695809E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2527 | ixz="1.97264023531489E-07" | Configuration field | Sets ixz to "1.97264023531489E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2528 | iyy="8.10377382222261E-06" | Configuration field | Sets iyy to "8.10377382222261E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2529 | iyz="-3.18047314667756E-07" | Configuration field | Sets iyz to "-3.18047314667756E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2530 | izz="1.8172684743536E-05" /&gt; | Configuration field | Sets izz to "1.8172684743536E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2531 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2532 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2533 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2534 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2535 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2536 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2537 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2538 | filename="meshes/right_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2539 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2540 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2541 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2542 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2543 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2544 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2545 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2546 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2547 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2548 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2549 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2550 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2551 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2552 | filename="meshes/right_link2.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link2.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2553 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2554 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2555 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2556 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2557 | name="right_joint2" | Configuration field | Sets name to "right_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2558 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2559 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2560 | xyz="0.022786 -0.043039 -0.059233" | Configuration field | Sets xyz to "0.022786 -0.043039 -0.059233". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2561 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2562 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2563 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2564 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2565 | link="right_link2" /&gt; | Configuration field | Sets link to "right_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2566 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2567 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2568 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2569 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2570 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2571 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2572 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2573 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2574 | joint="right_joint1" | Configuration field | Sets joint to "right_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2575 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2576 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2577 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2578 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2579 | name="right_link4"&gt; | Configuration field | Sets name to "right_link4"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2580 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2581 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2582 | xyz="0.0281972854196394 0.0278445505366352 -0.00938623119932044" | Configuration field | Sets xyz to "0.0281972854196394 0.0278445505366352 -0.00938623119932044". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2583 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2584 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2585 | value="0.0203237501202117" /&gt; | Configuration field | Sets value to "0.0203237501202117" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2586 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2587 | ixx="8.44286661950155E-07" | Configuration field | Sets ixx to "8.44286661950155E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2588 | ixy="-4.1869805912325E-07" | Configuration field | Sets ixy to "-4.1869805912325E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2589 | ixz="-2.15036110100873E-12" | Configuration field | Sets ixz to "-2.15036110100873E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2590 | iyy="4.90959334176622E-06" | Configuration field | Sets iyy to "4.90959334176622E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2591 | iyz="2.50859839891789E-14" | Configuration field | Sets iyz to "2.50859839891789E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2592 | izz="4.88890712917801E-06" /&gt; | Configuration field | Sets izz to "4.88890712917801E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2593 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2594 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2595 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2596 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2597 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2598 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2599 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2600 | filename="meshes/right_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2601 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2602 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2603 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2604 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2605 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2606 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2607 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2608 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2609 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2610 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2611 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2612 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2613 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2614 | filename="meshes/right_link4.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link4.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2615 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2616 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2617 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2618 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2619 | name="right_joint4" | Configuration field | Sets name to "right_joint4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2620 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2621 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2622 | xyz="0.043182 -0.04579 0" | Configuration field | Sets xyz to "0.043182 -0.04579 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2623 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2624 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2625 | link="right_link2" /&gt; | Configuration field | Sets link to "right_link2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2626 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2627 | link="right_link4" /&gt; | Configuration field | Sets link to "right_link4" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2628 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2629 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2630 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2631 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2632 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2633 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2634 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2635 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2636 | joint="right_joint2" | Configuration field | Sets joint to "right_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2637 | multiplier="-1" | Configuration field | Sets multiplier to "-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2638 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2639 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2640 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2641 | name="right_link5"&gt; | Configuration field | Sets name to "right_link5"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2642 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2643 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2644 | xyz="0.0171977063474686 0.0220137207199803 -0.00935146125962831" | Configuration field | Sets xyz to "0.0171977063474686 0.0220137207199803 -0.00935146125962831". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2645 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2646 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2647 | value="0.00905477894016241" /&gt; | Configuration field | Sets value to "0.00905477894016241" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2648 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2649 | ixx="1.76482236516288E-06" | Configuration field | Sets ixx to "1.76482236516288E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2650 | ixy="-1.09908418746098E-06" | Configuration field | Sets ixy to "-1.09908418746098E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2651 | ixz="-5.25688530562007E-15" | Configuration field | Sets ixz to "-5.25688530562007E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2652 | iyy="1.33793246136844E-06" | Configuration field | Sets iyy to "1.33793246136844E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2653 | iyz="-2.51436712790506E-17" | Configuration field | Sets iyz to "-2.51436712790506E-17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2654 | izz="2.38165348606961E-06" /&gt; | Configuration field | Sets izz to "2.38165348606961E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2655 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2656 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2657 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2658 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2659 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2660 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2661 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2662 | filename="meshes/right_link5.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2663 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2664 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2665 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2666 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2667 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2668 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2669 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2670 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2671 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2672 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2673 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2674 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2675 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2676 | filename="meshes/right_link5.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link5.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2677 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2678 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2679 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2680 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2681 | name="right_joint5" | Configuration field | Sets name to "right_joint5". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2682 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2683 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2684 | xyz="0.037516 0.019478 -0.055286" | Configuration field | Sets xyz to "0.037516 0.019478 -0.055286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2685 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2686 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2687 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2688 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2689 | link="right_link5" /&gt; | Configuration field | Sets link to "right_link5" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2690 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2691 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2692 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2693 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2694 | upper="0.925" | Configuration field | Sets upper to "0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2695 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2696 | velocity="0" /&gt; | Configuration field | Sets velocity to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2697 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2698 | joint="right_joint1" | Configuration field | Sets joint to "right_joint1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2699 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2700 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2701 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2702 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2703 | name="right_link6"&gt; | Configuration field | Sets name to "right_link6"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2704 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2705 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2706 | xyz="0.0171977063705079 -0.0220137207558635 -0.00935146123890655" | Configuration field | Sets xyz to "0.0171977063705079 -0.0220137207558635 -0.00935146123890655". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2707 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2708 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2709 | value="0.00905477890179401" /&gt; | Configuration field | Sets value to "0.00905477890179401" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2710 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2711 | ixx="1.76482235928743E-06" | Configuration field | Sets ixx to "1.76482235928743E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2712 | ixy="1.09908418412139E-06" | Configuration field | Sets ixy to "1.09908418412139E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2713 | ixz="6.77470977871522E-15" | Configuration field | Sets ixz to "6.77470977871522E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2714 | iyy="1.33793245801761E-06" | Configuration field | Sets iyy to "1.33793245801761E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2715 | iyz="-2.13943787240014E-15" | Configuration field | Sets iyz to "-2.13943787240014E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2716 | izz="2.38165347850042E-06" /&gt; | Configuration field | Sets izz to "2.38165347850042E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2717 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2718 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2719 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2720 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2721 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2722 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2723 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2724 | filename="meshes/right_link6.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2725 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2726 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2727 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2728 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2729 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2730 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2731 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2732 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2733 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2734 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2735 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2736 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2737 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2738 | filename="meshes/right_link6.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link6.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2739 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2740 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2741 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2742 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2743 | name="right_joint6" | Configuration field | Sets name to "right_joint6". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2744 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2745 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2746 | xyz="0.037516 -0.019556 -0.055286" | Configuration field | Sets xyz to "0.037516 -0.019556 -0.055286". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2747 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2748 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2749 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2750 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2751 | link="right_link6" /&gt; | Configuration field | Sets link to "right_link6" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2752 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2753 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2754 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2755 | lower="-0.925" | Configuration field | Sets lower to "-0.925". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2756 | upper="0" | Configuration field | Sets upper to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2757 | effort="100" | Configuration field | Sets effort to "100". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2758 | velocity="1" /&gt; | Configuration field | Sets velocity to "1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2759 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2760 | joint="right_joint2" | Configuration field | Sets joint to "right_joint2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2761 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2762 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2763 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2764 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2765 | name="right_link_Flange"&gt; | Configuration field | Sets name to "right_link_Flange"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2766 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2767 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2768 | xyz="0.00904036460093721 -9.03917189348789E-11 0.000393441133830726" | Configuration field | Sets xyz to "0.00904036460093721 -9.03917189348789E-11 0.000393441133830726". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2769 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2770 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2771 | value="0.0139886523044545" /&gt; | Configuration field | Sets value to "0.0139886523044545" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2772 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2773 | ixx="3.33382539864384E-06" | Configuration field | Sets ixx to "3.33382539864384E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2774 | ixy="-2.60843892609458E-15" | Configuration field | Sets ixy to "-2.60843892609458E-15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2775 | ixz="-2.1563018545546E-08" | Configuration field | Sets ixz to "-2.1563018545546E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2776 | iyy="1.89789021267794E-06" | Configuration field | Sets iyy to "1.89789021267794E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2777 | iyz="2.55399656626754E-14" | Configuration field | Sets iyz to "2.55399656626754E-14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2778 | izz="1.97123755230916E-06" /&gt; | Configuration field | Sets izz to "1.97123755230916E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2779 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2780 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2781 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2782 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2783 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2784 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2785 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2786 | filename="meshes/right_link_Flange.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link_Flange.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2787 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2788 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2789 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2790 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2791 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2792 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2793 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2794 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2795 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2796 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2797 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2798 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2799 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2800 | filename="meshes/right_link_Flange.STL" /&gt; | Configuration field | Sets filename to "meshes/right_link_Flange.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2801 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2802 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2803 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2804 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2805 | name="right_joint_Flange" | Configuration field | Sets name to "right_joint_Flange". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2806 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2807 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2808 | xyz="-0.067889 -3.8794E-05 -0.097619" | Configuration field | Sets xyz to "-0.067889 -3.8794E-05 -0.097619". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2809 | rpy="0 -0.2618 0" /&gt; | Configuration field | Sets rpy to "0 -0.2618 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2810 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2811 | link="right_JZ_base_link" /&gt; | Configuration field | Sets link to "right_JZ_base_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2812 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2813 | link="right_link_Flange" /&gt; | Configuration field | Sets link to "right_link_Flange" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2814 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2815 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2816 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2817 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2818 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2819 | &lt;link name="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2820 | &lt;joint name="head_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2821 | &lt;origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2822 | &lt;parent link="head_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2823 | &lt;child link="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2824 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2825 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2826 | &lt;link name="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2827 | &lt;joint name="waist_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2828 | &lt;origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2829 | &lt;parent link="trunk" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2830 | &lt;child link="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2831 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2832 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2833 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 2834 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2835 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2836 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2837 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2838 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2839 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-bba14c49402c93"></a>

#### 10.221 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_JZgripper/T2_31dof_JZgripper.xml

- Package and format — · xml · mode depends on caller. 386 lines.
- Role T2 31dof JZgripper — Robot descriptions, meshes and simulation assets.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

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
   25      <mesh name="left_wrist_roll_link" content_type="model/stl" file="left_wrist_roll_link.STL" />
   26      <mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" />
   27      <mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" />
   28      <mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" />
   29      <mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" />
   30      <mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" />
   31      <mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" />
   32      <mesh name="right_wrist_roll_link" content_type="model/stl" file="right_wrist_roll_link.STL" />
   33      <mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" />
   34      <mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" />
   35      <mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" />
   36      <mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" />
   37      <mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" />
   38      <mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" />
   39      <mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" />
   40      <mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" />
   41      <mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" />
   42      <mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" />
   43      <mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" />
   44      <mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" />
   45      <mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" />
   46      <mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" />
   47      <mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" />
   48      <mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" />
   49      <mesh name="logo" content_type="model/stl" file="logo.STL" />
   50      <mesh name="left_JZ_base_link" content_type="model/stl" file="left_JZ_base_link.STL" />
   51      <mesh name="left_link1" content_type="model/stl" file="left_link1.STL" />
   52      <mesh name="left_link3" content_type="model/stl" file="left_link3.STL" />
   53      <mesh name="left_link2" content_type="model/stl" file="left_link2.STL" />
   54      <mesh name="left_link4" content_type="model/stl" file="left_link4.STL" />
   55      <mesh name="left_link5" content_type="model/stl" file="left_link5.STL" />
   56      <mesh name="left_link6" content_type="model/stl" file="left_link6.STL" />
   57      <mesh name="left_link_Flange" content_type="model/stl" file="left_link_Flange.STL" />
   58      <mesh name="right_JZ_base_link" content_type="model/stl" file="right_JZ_base_link.STL" />
   59      <mesh name="right_link1" content_type="model/stl" file="right_link1.STL" />
   60      <mesh name="right_link3" content_type="model/stl" file="right_link3.STL" />
   61      <mesh name="right_link2" content_type="model/stl" file="right_link2.STL" />
   62      <mesh name="right_link4" content_type="model/stl" file="right_link4.STL" />
   63      <mesh name="right_link5" content_type="model/stl" file="right_link5.STL" />
   64      <mesh name="right_link6" content_type="model/stl" file="right_link6.STL" />
   65      <mesh name="right_link_Flange" content_type="model/stl" file="right_link_Flange.STL" />
   66      <texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" />
   67      <texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" />
   68      <material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" />
   69    </asset>
   70    <worldbody>
   71      <light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" />
   72      <geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" />
   73      <body name="trunk" pos="0 0 0.979">
   74        <inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" />
   75        <site name="imu" size="0.01" pos="0.0 0.0 0.0" />
   76        <joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" />
   77        <geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" />
   78        <geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" />
   79        <geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" />
   80        <body name="head_yaw_link" pos="0.0537 0 0.2174">
   81          <inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" />
   82          <joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" />
   83          <geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" />
   84          <body name="head_pitch_link" pos="0 0 0.08506">
   85            <inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" />
   86            <joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" />
   87            <geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" />
   88            <geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" />
   89          </body>
   90        </body>
   91        <body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0">
   92          <inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
   93          <joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
   94          <geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
   95          <body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0">
   96            <inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
   97            <joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
   98            <geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
   99            <body name="left_elbow_pitch_link" pos="0.00662 0.1084 0">
  100              <inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  101              <joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  102              <geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  103              <geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" />
  104              <body name="left_elbow_yaw_link" pos="0.0059 0.109 0">
  105                <inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  106                <joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" />
  107                <geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  108                <geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  109                <body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0">
  110                  <inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  111                  <joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  112                  <geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  113                  <geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  114                  <body name="left_wrist_yaw_link" pos="0 0.118 0">
  115                    <inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  116                    <joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" />
  117                    <geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  118                    <body name="left_wrist_roll_link">
  119                      <inertial pos="0.0719057 0.0143689 0.0168257" quat="0.156977 0.639972 0.0154462 0.752035" mass="0.320099" diaginertia="0.00206203 0.00196075 0.000379152" />
  120                      <joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" />
  121                      <geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  122                      <geom class="visual" pos="0.076 0.1585 0" quat="0.430457 0.430459 0.560987 0.560985" mesh="left_JZ_base_link" rgba="0.2078 0.2078 0.2078 1" />
  123                      <geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0.076 0.1585 0" quat="0.430457 0.430459 0.560987 0.560985" mesh="left_JZ_base_link" />
  124                      <geom class="visual" pos="-0.000721358 0.0676583 -3.84354e-05" quat="0.499998 0.5 0.500002 0.5" mesh="left_link_Flange" rgba="0.2078 0.2078 0.2078 1" />
  125                      <geom name="left_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.000721358 0.0676583 -3.84354e-05" quat="0.499998 0.5 0.500002 0.5" mesh="left_link_Flange" />
  126                      <body name="left_link1" pos="0.012888 0.165179 0.0429612" quat="0.499998 0.5 0.500002 0.5">
  127                        <inertial pos="0.0115012 0.0137058 -0.00861236" quat="0.647587 0.285198 -0.631899 0.316223" mass="0.020935" diaginertia="1.15252e-05 1.00242e-05 1.9567e-06" />
  128                        <joint name="left_joint1" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  129                        <geom class="visual" mesh="left_link1" rgba="0.2078 0.2078 0.2078 1" />
  130                        <geom name="left_link1_collision" class="collision" type="mesh" mesh="left_link1" />
  131                        <body name="left_link3" pos="0.043182 0.04579 0">
  132                          <inertial pos="0.0281973 -0.0278446 -0.00938622" quat="0.524737 0.524737 0.473973 0.473973" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" />
  133                          <joint name="left_joint3" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  134                          <geom class="visual" mesh="left_link3" rgba="0.2078 0.2078 0.2078 1" />
  135                          <geom name="left_link3_collision" class="collision" type="mesh" mesh="left_link3" />
  136                        </body>
  137                      </body>
  138                      <body name="left_link2" pos="0.0128877 0.165179 -0.0430388" quat="0.499998 0.5 0.500002 0.5">
  139                        <inertial pos="0.0105744 -0.0122454 -0.0114434" quat="0.293471 0.643786 -0.312814 0.633689" mass="0.0316632" diaginertia="1.81827e-05 1.55798e-05 3.1067e-06" />
  140                        <joint name="left_joint2" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  141                        <geom class="visual" mesh="left_link2" rgba="0.2078 0.2078 0.2078 1" />
  142                        <geom name="left_link2_collision" class="collision" type="mesh" mesh="left_link2" />
  143                        <body name="left_link4" pos="0.043182 -0.04579 0">
  144                          <inertial pos="0.0281973 0.0278446 -0.00938623" quat="0.473973 0.473973 0.524737 0.524737" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" />
  145                          <joint name="left_joint4" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  146                          <geom class="visual" mesh="left_link4" rgba="0.2078 0.2078 0.2078 1" />
  147                          <geom name="left_link4_collision" class="collision" type="mesh" mesh="left_link4" />
  148                        </body>
  149                      </body>
  150                      <body name="left_link5" pos="0.0128879 0.180428 0.0194782" quat="0.499998 0.5 0.500002 0.5">
  151                        <inertial pos="0.0171977 0.0220137 -0.00935146" quat="0.665502 0.665502 -0.238972 -0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" />
  152                        <joint name="left_joint5" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  153                        <geom class="visual" mesh="left_link5" rgba="0.2078 0.2078 0.2078 1" />
  154                        <geom name="left_link5_collision" class="collision" type="mesh" mesh="left_link5" />
  155                      </body>
  156                      <body name="left_link6" pos="0.0128878 0.180428 -0.0195558" quat="0.499998 0.5 0.500002 0.5">
  157                        <inertial pos="0.0171977 -0.0220137 -0.00935146" quat="0.665502 0.665502 0.238972 0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" />
  158                        <joint name="left_joint6" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  159                        <geom class="visual" mesh="left_link6" rgba="0.2078 0.2078 0.2078 1" />
  160                        <geom name="left_link6_collision" class="collision" type="mesh" mesh="left_link6" />
  161                      </body>
  162                    </body>
  163                  </body>
  164                </body>
  165              </body>
  166            </body>
  167          </body>
  168        </body>
  169        <body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0">
  170          <inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" />
  171          <joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" />
  172          <geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" />
  173          <body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0">
  174            <inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" />
  175            <joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" />
  176            <geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" />
  177            <body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0">
  178              <inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" />
  179              <joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" />
  180              <geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" />
  181              <geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" />
  182              <body name="right_elbow_yaw_link" pos="0.0059 -0.109 0">
  183                <inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" />
  184                <joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" />
  185                <geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" />
  186                <geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" />
  187                <body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0">
  188                  <inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" />
  189                  <joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" />
  190                  <geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" />
  191                  <geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" />
  192                  <body name="right_wrist_yaw_link" pos="0 -0.118 0">
  193                    <inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" />
  194                    <joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" />
  195                    <geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" />
  196                    <body name="right_wrist_roll_link">
  197                      <inertial pos="-0.00994146 -0.014266 -0.112944" quat="0.987484 0.0700453 0.0699988 0.122759" mass="0.320099" diaginertia="0.00474029 0.00467555 0.000386478" />
  198                      <joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" />
  199                      <geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" />
  200                      <geom class="visual" pos="0.076 -0.1585 0" quat="0.430457 -0.430459 0.560987 -0.560985" mesh="right_JZ_base_link" rgba="0.2078 0.2078 0.2078 1" />
  201                      <geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0.076 -0.1585 0" quat="0.430457 -0.430459 0.560987 -0.560985" mesh="right_JZ_base_link" />
  202                      <geom class="visual" pos="-0.000721358 -0.0676583 3.91526e-05" quat="0.499998 -0.5 0.500002 -0.5" mesh="right_link_Flange" rgba="0.2078 0.2078 0.2078 1" />
  203                      <geom name="right_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.000721358 -0.0676583 3.91526e-05" quat="0.499998 -0.5 0.500002 -0.5" mesh="right_link_Flange" />
  204                      <body name="right_link1" pos="0.0128877 -0.165179 -0.0429608" quat="0.499998 -0.5 0.500002 -0.5">
  205                        <inertial pos="0.0115012 0.0137058 -0.00861236" quat="0.647587 0.285198 -0.631899 0.316223" mass="0.020935" diaginertia="1.15252e-05 1.00242e-05 1.9567e-06" />
  206                        <joint name="right_joint1" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  207                        <geom class="visual" mesh="right_link1" rgba="0.2078 0.2078 0.2078 1" />
  208                        <geom name="right_link1_collision" class="collision" type="mesh" mesh="right_link1" />
  209                        <body name="right_link3" pos="0.043182 0.04579 0">
  210                          <inertial pos="0.0281973 -0.0278446 -0.00938622" quat="0.524737 0.524737 0.473973 0.473973" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" />
  211                          <joint name="right_joint3" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  212                          <geom class="visual" mesh="right_link3" rgba="0.2078 0.2078 0.2078 1" />
  213                          <geom name="right_link3_collision" class="collision" type="mesh" mesh="right_link3" />
  214                        </body>
  215                      </body>
  216                      <body name="right_link2" pos="0.012888 -0.165179 0.0430392" quat="0.499998 -0.5 0.500002 -0.5">
  217                        <inertial pos="0.0105744 -0.0122454 -0.0114434" quat="0.293471 0.643786 -0.312814 0.633689" mass="0.0316632" diaginertia="1.81827e-05 1.55798e-05 3.1067e-06" />
  218                        <joint name="right_joint2" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  219                        <geom class="visual" mesh="right_link2" rgba="0.2078 0.2078 0.2078 1" />
  220                        <geom name="right_link2_collision" class="collision" type="mesh" mesh="right_link2" />
  221                        <body name="right_link4" pos="0.043182 -0.04579 0">
  222                          <inertial pos="0.0281973 0.0278446 -0.00938623" quat="0.473973 0.473973 0.524737 0.524737" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" />
  223                          <joint name="right_joint4" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  224                          <geom class="visual" mesh="right_link4" rgba="0.2078 0.2078 0.2078 1" />
  225                          <geom name="right_link4_collision" class="collision" type="mesh" mesh="right_link4" />
  226                        </body>
  227                      </body>
  228                      <body name="right_link5" pos="0.0128878 -0.180428 -0.0194778" quat="0.499998 -0.5 0.500002 -0.5">
  229                        <inertial pos="0.0171977 0.0220137 -0.00935146" quat="0.665502 0.665502 -0.238972 -0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" />
  230                        <joint name="right_joint5" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" />
  231                        <geom class="visual" mesh="right_link5" rgba="0.2078 0.2078 0.2078 1" />
  232                        <geom name="right_link5_collision" class="collision" type="mesh" mesh="right_link5" />
  233                      </body>
  234                      <body name="right_link6" pos="0.0128879 -0.180428 0.0195562" quat="0.499998 -0.5 0.500002 -0.5">
  235                        <inertial pos="0.0171977 -0.0220137 -0.00935146" quat="0.665502 0.665502 0.238972 0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" />
  236                        <joint name="right_joint6" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" />
  237                        <geom class="visual" mesh="right_link6" rgba="0.2078 0.2078 0.2078 1" />
  238                        <geom name="right_link6_collision" class="collision" type="mesh" mesh="right_link6" />
  239                      </body>
  240                    </body>
  241                  </body>
  242                </body>
  243              </body>
  244            </body>
  245          </body>
  246        </body>
  247        <body name="waist_pitch_link" pos="0.0583 0 -0.0745">
  248          <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  249          <joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" />
  250          <geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" />
  251          <body name="waist_roll_link" pos="0.0027 0 -0.008">
  252            <inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" />
  253            <joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" />
  254            <geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  255            <body name="waist_yaw_link" pos="0 0 -0.0832">
  256              <inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" />
  257              <joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" />
  258              <geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" />
  259              <geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" />
  260              <body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0">
  261                <inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  262                <joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  263                <geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  264                <geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  265                <body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0">
  266                  <inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  267                  <joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" />
  268                  <geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  269                  <geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  270                  <body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095">
  271                    <inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  272                    <joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  273                    <geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  274                    <geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" />
  275                    <body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868">
  276                      <inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  277                      <joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  278                      <geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  279                      <geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  280                      <body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515">
  281                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  282                        <joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  283                        <geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  284                        <body name="left_ankle_roll_link" pos="0 0 -0.008">
  285                          <inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  286                          <joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  287                          <geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  288                          <geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  289                        </body>
  290                      </body>
  291                    </body>
  292                  </body>
  293                </body>
  294              </body>
  295              <body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0">
  296                <inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" />
  297                <joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" />
  298                <geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" />
  299                <geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" />
  300                <body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0">
  301                  <inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" />
  302                  <joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" />
  303                  <geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" />
  304                  <geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" />
  305                  <body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095">
  306                    <inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" />
  307                    <joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" />
  308                    <geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" />
  309                    <geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" />
  310                    <body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868">
  311                      <inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" />
  312                      <joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" />
  313                      <geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" />
  314                      <geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" />
  315                      <body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515">
  316                        <inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" />
  317                        <joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" />
  318                        <geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" />
  319                        <body name="right_ankle_roll_link" pos="0 0 -0.008">
  320                          <inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" />
  321                          <joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" />
  322                          <geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" />
  323                          <geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" />
  324                        </body>
  325                      </body>
  326                    </body>
  327                  </body>
  328                </body>
  329              </body>
  330            </body>
  331          </body>
  332        </body>
  333      </body>
  334    </worldbody>
  335    <actuator>
  336      <motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  337      <motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  338      <motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  339      <motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  340      <motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  341      <motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  342      <motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  343      <motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  344      <motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  345      <motor name="left_joint1" joint="left_joint1" ctrlrange="-100.0 100.0" ctrllimited="true" />
  346      <motor name="left_joint3" joint="left_joint3" ctrlrange="-100.0 100.0" ctrllimited="true" />
  347      <motor name="left_joint2" joint="left_joint2" ctrlrange="-100.0 100.0" ctrllimited="true" />
  348      <motor name="left_joint4" joint="left_joint4" ctrlrange="-100.0 100.0" ctrllimited="true" />
  349      <motor name="left_joint5" joint="left_joint5" ctrlrange="-100.0 100.0" ctrllimited="true" />
  350      <motor name="left_joint6" joint="left_joint6" ctrlrange="-100.0 100.0" ctrllimited="true" />
  351      <motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" />
  352      <motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  353      <motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  354      <motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" />
  355      <motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  356      <motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  357      <motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" />
  358      <motor name="right_joint1" joint="right_joint1" ctrlrange="-100.0 100.0" ctrllimited="true" />
  359      <motor name="right_joint3" joint="right_joint3" ctrlrange="-100.0 100.0" ctrllimited="true" />
  360      <motor name="right_joint2" joint="right_joint2" ctrlrange="-100.0 100.0" ctrllimited="true" />
  361      <motor name="right_joint4" joint="right_joint4" ctrlrange="-100.0 100.0" ctrllimited="true" />
  362      <motor name="right_joint5" joint="right_joint5" ctrlrange="-100.0 100.0" ctrllimited="true" />
  363      <motor name="right_joint6" joint="right_joint6" ctrlrange="-100.0 100.0" ctrllimited="true" />
  364      <motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" />
  365      <motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" />
  366      <motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  367      <motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  368      <motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  369      <motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  370      <motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  371      <motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  372      <motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  373      <motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  374      <motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  375      <motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  376      <motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" />
  377      <motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" />
  378      <motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" />
  379    </actuator>
  380    <sensor>
  381      <framepos name="position" objtype="site" noise="0.001" objname="imu" />
  382      <framequat name="orientation" objtype="site" noise="0.001" objname="imu" />
  383      <velocimeter name="linear-velocity" site="imu" noise="0.001" />
  384      <gyro name="angular-velocity" site="imu" noise="0.1" />
  385    </sensor>
  386  </mujoco>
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
| 25 | &lt;mesh name="left_wrist_roll_link" content_type="model/stl" file="left_wrist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 26 | &lt;mesh name="right_shoulder_pitch_link" content_type="model/stl" file="right_shoulder_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 27 | &lt;mesh name="right_shoulder_roll_link" content_type="model/stl" file="right_shoulder_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 28 | &lt;mesh name="right_elbow_pitch_link" content_type="model/stl" file="right_elbow_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 29 | &lt;mesh name="right_elbow_yaw_link" content_type="model/stl" file="right_elbow_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 30 | &lt;mesh name="right_wrist_pitch_link" content_type="model/stl" file="right_wrist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 31 | &lt;mesh name="right_wrist_yaw_link" content_type="model/stl" file="right_wrist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 32 | &lt;mesh name="right_wrist_roll_link" content_type="model/stl" file="right_wrist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 33 | &lt;mesh name="waist_pitch_link" content_type="model/stl" file="waist_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 34 | &lt;mesh name="waist_roll_link" content_type="model/stl" file="waist_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 35 | &lt;mesh name="waist_yaw_link" content_type="model/stl" file="waist_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 36 | &lt;mesh name="waist_yaw_link_collision" content_type="model/stl" file="waist_yaw_link_collision.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 37 | &lt;mesh name="left_hip_pitch_link" content_type="model/stl" file="left_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 38 | &lt;mesh name="left_hip_roll_link" content_type="model/stl" file="left_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 39 | &lt;mesh name="left_hip_yaw_link" content_type="model/stl" file="left_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 40 | &lt;mesh name="left_knee_pitch_link" content_type="model/stl" file="left_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 41 | &lt;mesh name="left_ankle_pitch_link" content_type="model/stl" file="left_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 42 | &lt;mesh name="left_ankle_roll_link" content_type="model/stl" file="left_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 43 | &lt;mesh name="right_hip_pitch_link" content_type="model/stl" file="right_hip_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 44 | &lt;mesh name="right_hip_roll_link" content_type="model/stl" file="right_hip_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 45 | &lt;mesh name="right_hip_yaw_link" content_type="model/stl" file="right_hip_yaw_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 46 | &lt;mesh name="right_knee_pitch_link" content_type="model/stl" file="right_knee_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 47 | &lt;mesh name="right_ankle_pitch_link" content_type="model/stl" file="right_ankle_pitch_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 48 | &lt;mesh name="right_ankle_roll_link" content_type="model/stl" file="right_ankle_roll_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 49 | &lt;mesh name="logo" content_type="model/stl" file="logo.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 50 | &lt;mesh name="left_JZ_base_link" content_type="model/stl" file="left_JZ_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 51 | &lt;mesh name="left_link1" content_type="model/stl" file="left_link1.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 52 | &lt;mesh name="left_link3" content_type="model/stl" file="left_link3.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 53 | &lt;mesh name="left_link2" content_type="model/stl" file="left_link2.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 54 | &lt;mesh name="left_link4" content_type="model/stl" file="left_link4.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 55 | &lt;mesh name="left_link5" content_type="model/stl" file="left_link5.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 56 | &lt;mesh name="left_link6" content_type="model/stl" file="left_link6.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 57 | &lt;mesh name="left_link_Flange" content_type="model/stl" file="left_link_Flange.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 58 | &lt;mesh name="right_JZ_base_link" content_type="model/stl" file="right_JZ_base_link.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 59 | &lt;mesh name="right_link1" content_type="model/stl" file="right_link1.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 60 | &lt;mesh name="right_link3" content_type="model/stl" file="right_link3.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 61 | &lt;mesh name="right_link2" content_type="model/stl" file="right_link2.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 62 | &lt;mesh name="right_link4" content_type="model/stl" file="right_link4.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 63 | &lt;mesh name="right_link5" content_type="model/stl" file="right_link5.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 64 | &lt;mesh name="right_link6" content_type="model/stl" file="right_link6.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 65 | &lt;mesh name="right_link_Flange" content_type="model/stl" file="right_link_Flange.STL" /&gt; | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 66 | &lt;texture type="skybox" builtin="gradient" rgb1="0.3 0.5 0.7" rgb2="0 0 0" width="512" height="512" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 67 | &lt;texture type="2d" name="groundplane" builtin="checker" mark="edge" rgb1="1 1 1" rgb2="1 1 1" markrgb="0 0 0" width="300" height="300" /&gt; | Markup element | Defines or closes the texture element. | Parsed by the owning manifest, model or markup loader. | texture |
| 68 | &lt;material name="groundplane" texture="groundplane" texuniform="true" texrepeat="5 5" reflectance="0" /&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 69 | &lt;/asset&gt; | Markup element | Defines or closes the asset element. | Parsed by the owning manifest, model or markup loader. | asset |
| 70 | &lt;worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 71 | &lt;light directional="true" diffuse=".6 .6 .6" specular="0.2 0.2 0.2" pos="0 0 4" dir="0 0 -1" /&gt; | Markup element | Defines or closes the light element. | Parsed by the owning manifest, model or markup loader. | light |
| 72 | &lt;geom name="floor" type="plane" pos="0 0 0" size="0 0 1" material="groundplane" condim="1" friction="0.8 0.005 0.0001" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 73 | &lt;body name="trunk" pos="0 0 0.979"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 74 | &lt;inertial pos="0.0500099 -0.000462952 0.0745613" quat="0.999961 0.00554327 -0.00557878 -0.00399809" mass="9.7147" diaginertia="0.0916871 0.066081 0.044497" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 75 | &lt;site name="imu" size="0.01" pos="0.0 0.0 0.0" /&gt; | Markup element | Defines or closes the site element. | Parsed by the owning manifest, model or markup loader. | site |
| 76 | &lt;joint name="world_joint" type="free" limited="false" actuatorfrclimited="false" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 77 | &lt;geom class="visual" mesh="trunk" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 78 | &lt;geom name="trunk_collision" class="collision" type="box" size="0.08 0.1 0.125" pos="0.06 0 0.09" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 79 | &lt;geom class="visual" mesh="logo" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 80 | &lt;body name="head_yaw_link" pos="0.0537 0 0.2174"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 81 | &lt;inertial pos="-2.7e-05 -0.002413 0.075111" quat="0.999513 -0.0174248 0.00101744 -0.0258577" mass="0.57676" diaginertia="0.000682053 0.000663354 0.000329593" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 82 | &lt;joint name="aa_head_yaw_joint" pos="0 0 0" axis="0 0 1" range="-1.09956 1.09956" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 83 | &lt;geom class="visual" mesh="head_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 84 | &lt;body name="head_pitch_link" pos="0 0 0.08506"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 85 | &lt;inertial pos="0.030031 0.000746 0.054589" quat="0.279159 0.704336 0.55384 0.345314" mass="0.98608" diaginertia="0.0050744 0.00459833 0.00443126" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 86 | &lt;joint name="head_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.314159 0.401426" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 87 | &lt;geom class="visual" mesh="head_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 88 | &lt;geom name="head_pitch_link_collision" class="collision" type="mesh" mesh="head_pitch_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 89 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 90 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 91 | &lt;body name="left_shoulder_pitch_link" pos="0.0615 0.11422 0.16458" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 92 | &lt;inertial pos="0.011491 0.04675 -0.010016" quat="0.137627 0.421939 -0.697137 0.563051" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 93 | &lt;joint name="left_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 94 | &lt;geom class="visual" mesh="left_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 95 | &lt;body name="left_shoulder_roll_link" pos="0 0.04926 -0.0107" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 96 | &lt;inertial pos="0.010335 0.072674 7.4e-05" quat="0.561671 0.410443 -0.576946 0.428013" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 97 | &lt;joint name="left_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 98 | &lt;geom class="visual" mesh="left_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 99 | &lt;body name="left_elbow_pitch_link" pos="0.00662 0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 100 | &lt;inertial pos="0.006651 0.089887 0.003695" quat="0.718764 0.681626 0.0891322 -0.104022" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 101 | &lt;joint name="left_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 102 | &lt;geom class="visual" mesh="left_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 103 | &lt;geom name="left_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 -0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 104 | &lt;body name="left_elbow_yaw_link" pos="0.0059 0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 105 | &lt;inertial pos="-0.00138 0.061499 0.004207" quat="0.580859 0.813927 0.0111088 -0.00121465" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 106 | &lt;joint name="left_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.10312 0.0" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 107 | &lt;geom class="visual" mesh="left_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 108 | &lt;geom name="left_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 109 | &lt;body name="left_wrist_pitch_link" pos="-0.00092228 0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 110 | &lt;inertial pos="-1.9e-05 0.047083 0.00156" quat="0.691511 0.722366 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 111 | &lt;joint name="left_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 112 | &lt;geom class="visual" mesh="left_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 113 | &lt;geom name="left_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 114 | &lt;body name="left_wrist_yaw_link" pos="0 0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 115 | &lt;inertial pos="0.004067 -0.001319 0.000413" quat="0.701072 0.290394 0.601707 0.249235" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 116 | &lt;joint name="left_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.748746 0.678933" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 117 | &lt;geom class="visual" mesh="left_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 118 | &lt;body name="left_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 119 | &lt;inertial pos="0.0719057 0.0143689 0.0168257" quat="0.156977 0.639972 0.0154462 0.752035" mass="0.320099" diaginertia="0.00206203 0.00196075 0.000379152" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 120 | &lt;joint name="left_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.36136 0.925025" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 121 | &lt;geom class="visual" mesh="left_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 122 | &lt;geom class="visual" pos="0.076 0.1585 0" quat="0.430457 0.430459 0.560987 0.560985" mesh="left_JZ_base_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 123 | &lt;geom name="left_wrist_roll_link_collision" class="collision" type="mesh" pos="0.076 0.1585 0" quat="0.430457 0.430459 0.560987 0.560985" mesh="left_JZ_base_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 124 | &lt;geom class="visual" pos="-0.000721358 0.0676583 -3.84354e-05" quat="0.499998 0.5 0.500002 0.5" mesh="left_link_Flange" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 125 | &lt;geom name="left_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.000721358 0.0676583 -3.84354e-05" quat="0.499998 0.5 0.500002 0.5" mesh="left_link_Flange" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 126 | &lt;body name="left_link1" pos="0.012888 0.165179 0.0429612" quat="0.499998 0.5 0.500002 0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 127 | &lt;inertial pos="0.0115012 0.0137058 -0.00861236" quat="0.647587 0.285198 -0.631899 0.316223" mass="0.020935" diaginertia="1.15252e-05 1.00242e-05 1.9567e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 128 | &lt;joint name="left_joint1" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 129 | &lt;geom class="visual" mesh="left_link1" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 130 | &lt;geom name="left_link1_collision" class="collision" type="mesh" mesh="left_link1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 131 | &lt;body name="left_link3" pos="0.043182 0.04579 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 132 | &lt;inertial pos="0.0281973 -0.0278446 -0.00938622" quat="0.524737 0.524737 0.473973 0.473973" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 133 | &lt;joint name="left_joint3" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 134 | &lt;geom class="visual" mesh="left_link3" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 135 | &lt;geom name="left_link3_collision" class="collision" type="mesh" mesh="left_link3" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 136 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 137 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 138 | &lt;body name="left_link2" pos="0.0128877 0.165179 -0.0430388" quat="0.499998 0.5 0.500002 0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 139 | &lt;inertial pos="0.0105744 -0.0122454 -0.0114434" quat="0.293471 0.643786 -0.312814 0.633689" mass="0.0316632" diaginertia="1.81827e-05 1.55798e-05 3.1067e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 140 | &lt;joint name="left_joint2" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 141 | &lt;geom class="visual" mesh="left_link2" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 142 | &lt;geom name="left_link2_collision" class="collision" type="mesh" mesh="left_link2" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 143 | &lt;body name="left_link4" pos="0.043182 -0.04579 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 144 | &lt;inertial pos="0.0281973 0.0278446 -0.00938623" quat="0.473973 0.473973 0.524737 0.524737" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 145 | &lt;joint name="left_joint4" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 146 | &lt;geom class="visual" mesh="left_link4" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 147 | &lt;geom name="left_link4_collision" class="collision" type="mesh" mesh="left_link4" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 148 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 149 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 150 | &lt;body name="left_link5" pos="0.0128879 0.180428 0.0194782" quat="0.499998 0.5 0.500002 0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 151 | &lt;inertial pos="0.0171977 0.0220137 -0.00935146" quat="0.665502 0.665502 -0.238972 -0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 152 | &lt;joint name="left_joint5" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 153 | &lt;geom class="visual" mesh="left_link5" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 154 | &lt;geom name="left_link5_collision" class="collision" type="mesh" mesh="left_link5" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 155 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 156 | &lt;body name="left_link6" pos="0.0128878 0.180428 -0.0195558" quat="0.499998 0.5 0.500002 0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 157 | &lt;inertial pos="0.0171977 -0.0220137 -0.00935146" quat="0.665502 0.665502 0.238972 0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 158 | &lt;joint name="left_joint6" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 159 | &lt;geom class="visual" mesh="left_link6" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 160 | &lt;geom name="left_link6_collision" class="collision" type="mesh" mesh="left_link6" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 161 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 162 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 163 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 164 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 165 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 166 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 167 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 168 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 169 | &lt;body name="right_shoulder_pitch_link" pos="0.0615 -0.11422 0.16458" quat="0.997564 -0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 170 | &lt;inertial pos="0.011491 -0.04675 -0.010016" quat="0.421939 0.137627 -0.563051 0.697137" mass="0.827" diaginertia="0.000566316 0.000545021 0.000484663" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 171 | &lt;joint name="right_shoulder_pitch_joint" pos="0 0 0" axis="0 1 0" range="-3.01942 1.71042" actuatorfrcrange="-74 74" armature="0.017" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 172 | &lt;geom class="visual" mesh="right_shoulder_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 173 | &lt;body name="right_shoulder_roll_link" pos="0 -0.04926 -0.0107" quat="0.997564 0.0697583 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 174 | &lt;inertial pos="0.010335 -0.072674 7.4e-05" quat="0.410443 0.561671 -0.428013 0.576946" mass="0.8301" diaginertia="0.00121306 0.00116387 0.000631073" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;joint name="right_shoulder_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.51844 1.51844" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 176 | &lt;geom class="visual" mesh="right_shoulder_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 177 | &lt;body name="right_elbow_pitch_link" pos="0.00662 -0.1084 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 178 | &lt;inertial pos="0.006651 -0.089887 0.003695" quat="0.681626 0.718764 0.104022 -0.0891322" mass="0.95" diaginertia="0.0017803 0.00173845 0.000576249" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 179 | &lt;joint name="right_elbow_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 180 | &lt;geom class="visual" mesh="right_elbow_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 181 | &lt;geom name="right_upperarm_collision" class="collision" type="cylinder" size="0.04 0.075" pos="0 0.04 0" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 182 | &lt;body name="right_elbow_yaw_link" pos="0.0059 -0.109 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 183 | &lt;inertial pos="-0.00138 -0.061499 0.004207" quat="0.813927 0.580859 0.00121465 -0.0111088" mass="0.51398" diaginertia="0.000702052 0.000683825 0.000326123" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 184 | &lt;joint name="right_elbow_yaw_joint" pos="0 0 0" axis="0 0 1" range="0.0 2.10312" actuatorfrcrange="-60 60" armature="0.0137" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 185 | &lt;geom class="visual" mesh="right_elbow_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 186 | &lt;geom name="right_forearm_collision" class="collision" type="cylinder" size="0.035 0.04" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 187 | &lt;body name="right_wrist_pitch_link" pos="-0.00092228 -0.094 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 188 | &lt;inertial pos="-1.9e-05 -0.047083 0.00156" quat="0.722366 0.691511 0 0" mass="0.58371" diaginertia="0.000669 0.000593306 0.000432694" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 189 | &lt;joint name="right_wrist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.05949 2.05949" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 190 | &lt;geom class="visual" mesh="right_wrist_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 191 | &lt;geom name="right_wrist_pitch_link_collision" class="collision" type="cylinder" size="0.035 0.05" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 192 | &lt;body name="right_wrist_yaw_link" pos="0 -0.118 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 193 | &lt;inertial pos="0.004067 0.001319 0.000413" quat="0.249235 0.601707 0.290394 0.701072" mass="0.35861" diaginertia="0.000241217 0.000233 0.000231783" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 194 | &lt;joint name="right_wrist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-0.678933 0.748746" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 195 | &lt;geom class="visual" mesh="right_wrist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 196 | &lt;body name="right_wrist_roll_link"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 197 | &lt;inertial pos="-0.00994146 -0.014266 -0.112944" quat="0.987484 0.0700453 0.0699988 0.122759" mass="0.320099" diaginertia="0.00474029 0.00467555 0.000386478" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 198 | &lt;joint name="right_wrist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.925025 1.36136" actuatorfrcrange="-22 22" armature="0.007209" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 199 | &lt;geom class="visual" mesh="right_wrist_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 200 | &lt;geom class="visual" pos="0.076 -0.1585 0" quat="0.430457 -0.430459 0.560987 -0.560985" mesh="right_JZ_base_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 201 | &lt;geom name="right_wrist_roll_link_collision" class="collision" type="mesh" pos="0.076 -0.1585 0" quat="0.430457 -0.430459 0.560987 -0.560985" mesh="right_JZ_base_link" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 202 | &lt;geom class="visual" pos="-0.000721358 -0.0676583 3.91526e-05" quat="0.499998 -0.5 0.500002 -0.5" mesh="right_link_Flange" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 203 | &lt;geom name="right_wrist_roll_link_collision_1" class="collision" type="mesh" pos="-0.000721358 -0.0676583 3.91526e-05" quat="0.499998 -0.5 0.500002 -0.5" mesh="right_link_Flange" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 204 | &lt;body name="right_link1" pos="0.0128877 -0.165179 -0.0429608" quat="0.499998 -0.5 0.500002 -0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 205 | &lt;inertial pos="0.0115012 0.0137058 -0.00861236" quat="0.647587 0.285198 -0.631899 0.316223" mass="0.020935" diaginertia="1.15252e-05 1.00242e-05 1.9567e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 206 | &lt;joint name="right_joint1" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 207 | &lt;geom class="visual" mesh="right_link1" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 208 | &lt;geom name="right_link1_collision" class="collision" type="mesh" mesh="right_link1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 209 | &lt;body name="right_link3" pos="0.043182 0.04579 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 210 | &lt;inertial pos="0.0281973 -0.0278446 -0.00938622" quat="0.524737 0.524737 0.473973 0.473973" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 211 | &lt;joint name="right_joint3" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 212 | &lt;geom class="visual" mesh="right_link3" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 213 | &lt;geom name="right_link3_collision" class="collision" type="mesh" mesh="right_link3" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 214 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 215 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 216 | &lt;body name="right_link2" pos="0.012888 -0.165179 0.0430392" quat="0.499998 -0.5 0.500002 -0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 217 | &lt;inertial pos="0.0105744 -0.0122454 -0.0114434" quat="0.293471 0.643786 -0.312814 0.633689" mass="0.0316632" diaginertia="1.81827e-05 1.55798e-05 3.1067e-06" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 218 | &lt;joint name="right_joint2" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 219 | &lt;geom class="visual" mesh="right_link2" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 220 | &lt;geom name="right_link2_collision" class="collision" type="mesh" mesh="right_link2" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 221 | &lt;body name="right_link4" pos="0.043182 -0.04579 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 222 | &lt;inertial pos="0.0281973 0.0278446 -0.00938623" quat="0.473973 0.473973 0.524737 0.524737" mass="0.0203238" diaginertia="4.95227e-06 4.88891e-06 8.01612e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 223 | &lt;joint name="right_joint4" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 224 | &lt;geom class="visual" mesh="right_link4" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 225 | &lt;geom name="right_link4_collision" class="collision" type="mesh" mesh="right_link4" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 226 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 227 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 228 | &lt;body name="right_link5" pos="0.0128878 -0.180428 -0.0194778" quat="0.499998 -0.5 0.500002 -0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 229 | &lt;inertial pos="0.0171977 0.0220137 -0.00935146" quat="0.665502 0.665502 -0.238972 -0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 230 | &lt;joint name="right_joint5" pos="0 0 0" axis="0 0 -1" range="0 0.925" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 231 | &lt;geom class="visual" mesh="right_link5" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 232 | &lt;geom name="right_link5_collision" class="collision" type="mesh" mesh="right_link5" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 233 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 234 | &lt;body name="right_link6" pos="0.0128879 -0.180428 0.0195562" quat="0.499998 -0.5 0.500002 -0.5"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 235 | &lt;inertial pos="0.0171977 -0.0220137 -0.00935146" quat="0.665502 0.665502 0.238972 0.238972" mass="0.00905478" diaginertia="2.671e-06 2.38165e-06 4.31759e-07" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 236 | &lt;joint name="right_joint6" pos="0 0 0" axis="0 0 -1" range="-0.925 0" actuatorfrcrange="-100 100" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 237 | &lt;geom class="visual" mesh="right_link6" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 238 | &lt;geom name="right_link6_collision" class="collision" type="mesh" mesh="right_link6" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 239 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 240 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 241 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 242 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 243 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 244 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 245 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 246 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 247 | &lt;body name="waist_pitch_link" pos="0.0583 0 -0.0745"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 248 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1325" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 249 | &lt;joint name="waist_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.750492 0.558505" actuatorfrcrange="-138 138" armature="0.039514279799999996" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 250 | &lt;geom class="visual" mesh="waist_pitch_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 251 | &lt;body name="waist_roll_link" pos="0.0027 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 252 | &lt;inertial pos="0.00039 0.000105 -0.06002" quat="0.707453 -0.00426775 -0.00511214 0.706729" mass="1.62248" diaginertia="0.001829 0.00181615 0.000986853" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 253 | &lt;joint name="waist_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.357792 0.357792" actuatorfrcrange="-144 144" armature="0.0524116653" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 254 | &lt;geom class="visual" mesh="waist_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 255 | &lt;body name="waist_yaw_link" pos="0 0 -0.0832"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 256 | &lt;inertial pos="0.000386 2e-06 -0.079302" quat="0.706976 0.706959 -0.0143755 0.0136871" mass="3.44095" diaginertia="0.00996784 0.00943817 0.004833" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 257 | &lt;joint name="waist_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.40855 2.40855" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 258 | &lt;geom class="visual" mesh="waist_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 259 | &lt;geom name="waist_collision" class="collision" type="mesh" mesh="waist_yaw_link_collision" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 260 | &lt;body name="left_hip_pitch_link" pos="0 0.076211 -0.090904" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 261 | &lt;inertial pos="-0.01281 0.039172 -0.056087" quat="0.963841 -0.194663 -0.0920339 -0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 262 | &lt;joint name="left_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 263 | &lt;geom class="visual" mesh="left_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 264 | &lt;geom name="left_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 265 | &lt;body name="left_hip_roll_link" pos="0 0.040414 -0.058925" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 266 | &lt;inertial pos="0.021535 0.000342 -0.029932" quat="0.978625 0.000991497 -0.20505 -0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 267 | &lt;joint name="left_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.575959 1.53589" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 268 | &lt;geom class="visual" mesh="left_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 269 | &lt;geom name="left_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 270 | &lt;body name="left_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 271 | &lt;inertial pos="-0.012074 -0.0088744 -0.120867" quat="0.912874 0.018891 -0.0933464 0.396976" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 272 | &lt;joint name="left_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 273 | &lt;geom class="visual" mesh="left_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 274 | &lt;geom name="left_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 -0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 275 | &lt;body name="left_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 276 | &lt;inertial pos="0.026976 0.001486 -0.136575" quat="0.445975 0.0474902 0.00458236 0.893773" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 277 | &lt;joint name="left_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 278 | &lt;geom class="visual" mesh="left_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 279 | &lt;geom name="left_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 280 | &lt;body name="left_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 281 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 282 | &lt;joint name="left_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 283 | &lt;geom class="visual" mesh="left_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 284 | &lt;body name="left_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 285 | &lt;inertial pos="0.028351 -5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 286 | &lt;joint name="left_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 287 | &lt;geom class="visual" mesh="left_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 288 | &lt;geom name="left_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 289 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 290 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 291 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 292 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 293 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 294 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 295 | &lt;body name="right_hip_pitch_link" pos="0 -0.076211 -0.090904" quat="0.991445 0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 296 | &lt;inertial pos="-0.01281 -0.039172 -0.056087" quat="0.963841 0.194663 -0.0920339 0.15699" mass="1.4465" diaginertia="0.0015006 0.00136936 0.00116305" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 297 | &lt;joint name="right_hip_pitch_joint" pos="0 0 0" axis="0 1 0" range="-2.93215 2.23402" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 298 | &lt;geom class="visual" mesh="right_hip_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 299 | &lt;geom name="right_hip_pitch_link_collision" class="collision" type="cylinder" size="0.04 0.055" pos="-0.006 -0.040414 -0.058925" quat="0.707107 0 0.707107 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 300 | &lt;body name="right_hip_roll_link" pos="0 -0.040414 -0.058925" quat="0.991445 -0.130526 0 0"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 301 | &lt;inertial pos="0.021535 -0.000342 -0.029932" quat="0.978625 -0.000991497 -0.20505 0.0157184" mass="0.409" diaginertia="0.000680482 0.000595922 0.000367595" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 302 | &lt;joint name="right_hip_roll_joint" pos="0 0 0" axis="1 0 0" range="-1.53589 0.575959" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 303 | &lt;geom class="visual" mesh="right_hip_roll_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 304 | &lt;geom name="right_thigh_collision" class="collision" type="cylinder" size="0.05 0.06" pos="0.005 0 -0.12" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 305 | &lt;body name="right_hip_yaw_link" pos="0.0052077 0 -0.069095"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 306 | &lt;inertial pos="-0.012074 0.0088744 -0.120867" quat="0.396976 -0.0933464 0.018891 0.912874" mass="3.0381" diaginertia="0.0243295 0.0227178 0.00294469" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 307 | &lt;joint name="right_hip_yaw_joint" pos="0 0 0" axis="0 0 1" range="-2.75762 2.75762" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 308 | &lt;geom class="visual" mesh="right_hip_yaw_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 309 | &lt;geom name="right_knee_collision" class="collision" type="cylinder" size="0.05 0.055" pos="-0.025 0.013 -0.205" quat="0.707107 0.707107 0 0" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 310 | &lt;body name="right_knee_pitch_link" pos="-0.0283 0 -0.20868"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 311 | &lt;inertial pos="0.026976 -0.001486 -0.136575" quat="0.893773 0.00458236 0.0474902 0.445975" mass="2.7266" diaginertia="0.016834 0.0165034 0.00216458" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 312 | &lt;joint name="right_knee_pitch_joint" pos="0 0 0" axis="0 1 0" range="0.0 2.58309" actuatorfrcrange="-135 135" armature="0.0281" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 313 | &lt;geom class="visual" mesh="right_knee_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 314 | &lt;geom name="right_calf_collision" class="collision" type="box" size="0.0525 0.045 0.085" pos="0.026 0 -0.17" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 315 | &lt;body name="right_ankle_pitch_link" pos="0.029576 0 -0.33515"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 316 | &lt;inertial pos="-0.000276 0 -0.003164" quat="0.5 0.5 -0.5 0.5" mass="0.1274" diaginertia="2.7e-05 1.9e-05 1.8e-05" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 317 | &lt;joint name="right_ankle_pitch_joint" pos="0 0 0" axis="0 1 0" range="-0.837758 0.575959" actuatorfrcrange="-132 132" armature="0.0358941096" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 318 | &lt;geom class="visual" mesh="right_ankle_pitch_link" rgba="0.847 0.847 0.847 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 319 | &lt;body name="right_ankle_roll_link" pos="0 0 -0.008"&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 320 | &lt;inertial pos="0.028351 5.8e-05 -0.012984" quat="3.30175e-05 0.686047 -0.000943244 0.727556" mass="0.5237" diaginertia="0.00177117 0.001677 0.000268825" /&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 321 | &lt;joint name="right_ankle_roll_joint" pos="0 0 0" axis="1 0 0" range="-0.314159 0.314159" actuatorfrcrange="-72 72" armature="0.01333560603" /&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 322 | &lt;geom class="visual" mesh="right_ankle_roll_link" rgba="0.2078 0.2078 0.2078 1" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 323 | &lt;geom name="right_ankle_collision" class="collision" type="box" size="0.10791 0.040886 0.037616" pos="0.042485 0 0.005110" /&gt; | Markup element | Defines or closes the geom element. | Parsed by the owning manifest, model or markup loader. | geom |
| 324 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 325 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 326 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 327 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 328 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 329 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 330 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 331 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 332 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 333 | &lt;/body&gt; | Markup element | Defines or closes the body element. | Parsed by the owning manifest, model or markup loader. | body |
| 334 | &lt;/worldbody&gt; | Markup element | Defines or closes the worldbody element. | Parsed by the owning manifest, model or markup loader. | worldbody |
| 335 | &lt;actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 336 | &lt;motor name="aa_head_yaw_joint" joint="aa_head_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 337 | &lt;motor name="head_pitch_joint" joint="head_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 338 | &lt;motor name="left_shoulder_pitch_joint" joint="left_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 339 | &lt;motor name="left_shoulder_roll_joint" joint="left_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 340 | &lt;motor name="left_elbow_pitch_joint" joint="left_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 341 | &lt;motor name="left_elbow_yaw_joint" joint="left_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 342 | &lt;motor name="left_wrist_pitch_joint" joint="left_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 343 | &lt;motor name="left_wrist_yaw_joint" joint="left_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 344 | &lt;motor name="left_wrist_roll_joint" joint="left_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 345 | &lt;motor name="left_joint1" joint="left_joint1" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 346 | &lt;motor name="left_joint3" joint="left_joint3" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 347 | &lt;motor name="left_joint2" joint="left_joint2" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 348 | &lt;motor name="left_joint4" joint="left_joint4" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 349 | &lt;motor name="left_joint5" joint="left_joint5" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 350 | &lt;motor name="left_joint6" joint="left_joint6" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 351 | &lt;motor name="right_shoulder_pitch_joint" joint="right_shoulder_pitch_joint" ctrlrange="-74.0 74.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 352 | &lt;motor name="right_shoulder_roll_joint" joint="right_shoulder_roll_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 353 | &lt;motor name="right_elbow_pitch_joint" joint="right_elbow_pitch_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 354 | &lt;motor name="right_elbow_yaw_joint" joint="right_elbow_yaw_joint" ctrlrange="-60.0 60.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 355 | &lt;motor name="right_wrist_pitch_joint" joint="right_wrist_pitch_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 356 | &lt;motor name="right_wrist_yaw_joint" joint="right_wrist_yaw_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 357 | &lt;motor name="right_wrist_roll_joint" joint="right_wrist_roll_joint" ctrlrange="-22.0 22.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 358 | &lt;motor name="right_joint1" joint="right_joint1" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 359 | &lt;motor name="right_joint3" joint="right_joint3" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 360 | &lt;motor name="right_joint2" joint="right_joint2" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 361 | &lt;motor name="right_joint4" joint="right_joint4" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 362 | &lt;motor name="right_joint5" joint="right_joint5" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 363 | &lt;motor name="right_joint6" joint="right_joint6" ctrlrange="-100.0 100.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 364 | &lt;motor name="waist_pitch_joint" joint="waist_pitch_joint" ctrlrange="-138.0 138.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 365 | &lt;motor name="waist_roll_joint" joint="waist_roll_joint" ctrlrange="-144.0 144.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 366 | &lt;motor name="waist_yaw_joint" joint="waist_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 367 | &lt;motor name="left_hip_pitch_joint" joint="left_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 368 | &lt;motor name="left_hip_roll_joint" joint="left_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 369 | &lt;motor name="left_hip_yaw_joint" joint="left_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 370 | &lt;motor name="left_knee_pitch_joint" joint="left_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 371 | &lt;motor name="left_ankle_pitch_joint" joint="left_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 372 | &lt;motor name="left_ankle_roll_joint" joint="left_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 373 | &lt;motor name="right_hip_pitch_joint" joint="right_hip_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 374 | &lt;motor name="right_hip_roll_joint" joint="right_hip_roll_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 375 | &lt;motor name="right_hip_yaw_joint" joint="right_hip_yaw_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 376 | &lt;motor name="right_knee_pitch_joint" joint="right_knee_pitch_joint" ctrlrange="-135.0 135.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 377 | &lt;motor name="right_ankle_pitch_joint" joint="right_ankle_pitch_joint" ctrlrange="-132.0 132.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 378 | &lt;motor name="right_ankle_roll_joint" joint="right_ankle_roll_joint" ctrlrange="-72.0 72.0" ctrllimited="true" /&gt; | Markup element | Defines or closes the motor element. | Parsed by the owning manifest, model or markup loader. | motor |
| 379 | &lt;/actuator&gt; | Markup element | Defines or closes the actuator element. | Parsed by the owning manifest, model or markup loader. | actuator |
| 380 | &lt;sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 381 | &lt;framepos name="position" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framepos element. | Parsed by the owning manifest, model or markup loader. | framepos |
| 382 | &lt;framequat name="orientation" objtype="site" noise="0.001" objname="imu" /&gt; | Markup element | Defines or closes the framequat element. | Parsed by the owning manifest, model or markup loader. | framequat |
| 383 | &lt;velocimeter name="linear-velocity" site="imu" noise="0.001" /&gt; | Markup element | Defines or closes the velocimeter element. | Parsed by the owning manifest, model or markup loader. | velocimeter |
| 384 | &lt;gyro name="angular-velocity" site="imu" noise="0.1" /&gt; | Markup element | Defines or closes the gyro element. | Parsed by the owning manifest, model or markup loader. | gyro |
| 385 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 386 | &lt;/mujoco&gt; | Markup element | Defines or closes the mujoco element. | Parsed by the owning manifest, model or markup loader. | mujoco |

