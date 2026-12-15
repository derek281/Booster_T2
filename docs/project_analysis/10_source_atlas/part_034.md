# Source atlas · Part 34

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_033.md) · [Next part](part_035.md)

<a id="f-d980a629778e03"></a>

#### 10.226 Booster_T2/assets/booster_assets/robots/T2/T2_31dof_YSgripper/T2_31dof_YSgripper.urdf

- Package and format — · xml · mode depends on caller. 3372 lines.
- Role T2 31dof YSgripper — Robot descriptions, meshes and simulation assets.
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
 1847    <link
 1848      name="left_gripper_base">
 1849      <inertial>
 1850        <origin
 1851          xyz="-0.000214158460654316 0.000292195841677967 0.0609105681630206"
 1852          rpy="0 0 0" />
 1853        <mass
 1854          value="0.211249914740315" />
 1855        <inertia
 1856          ixx="0.000212280073154038"
 1857          ixy="8.10414731017222E-09"
 1858          ixz="-3.03276409122901E-07"
 1859          iyy="0.000158008587819615"
 1860          iyz="-8.05585795915661E-08"
 1861          izz="5.95883987132076E-05" />
 1862      </inertial>
 1863      <visual>
 1864        <origin
 1865          xyz="0 0 0"
 1866          rpy="0 0 0" />
 1867        <geometry>
 1868          <mesh
 1869            filename="meshes/left_gripper_base.STL" />
 1870        </geometry>
 1871        <material
 1872          name="">
 1873          <color
 1874            rgba="0.2078 0.2078 0.2078 1" />
 1875        </material>
 1876      </visual>
 1877      <collision>
 1878        <origin
 1879          xyz="0 0 0"
 1880          rpy="0 0 0" />
 1881        <geometry>
 1882          <mesh
 1883            filename="meshes/left_gripper_base.STL" />
 1884        </geometry>
 1885      </collision>
 1886    </link>
 1887  <joint
 1888      name="left_gripper_base_joint"
 1889      type="fixed">
 1890      <origin
 1891        xyz="0 0.065 0"
 1892        rpy="-1.5708 3.1416 0" />
 1893      <parent
 1894        link="left_wrist_roll_link" />
 1895      <child
 1896        link="left_gripper_base" />
 1897      <axis
 1898        xyz="0 0 0" />
 1899    </joint>
 1900    <link
 1901      name="left_right_link_base">
 1902      <inertial>
 1903        <origin
 1904          xyz="-1.38777878078145E-16 9.71445146547012E-17 0.0125"
 1905          rpy="0 0 0" />
 1906        <mass
 1907          value="0.00131386586306608" />
 1908        <inertia
 1909          ixx="6.52699410507909E-08"
 1910          ixy="3.77362781412552E-27"
 1911          ixz="1.11115498195504E-25"
 1912          iyy="6.52699410507909E-08"
 1913          iyz="-5.25640148790293E-24"
 1914          izz="1.46158303311816E-09" />
 1915      </inertial>
 1916      <visual>
 1917        <origin
 1918          xyz="0 0 0"
 1919          rpy="0 0 0" />
 1920        <geometry>
 1921          <mesh
 1922            filename="meshes/left_right_link_base.STL" />
 1923        </geometry>
 1924        <material
 1925          name="">
 1926          <color
 1927            rgba="0.2078 0.2078 0.2078 1" />
 1928        </material>
 1929      </visual>
 1930      <collision>
 1931        <origin
 1932          xyz="0 0 0"
 1933          rpy="0 0 0" />
 1934        <geometry>
 1935          <mesh
 1936            filename="meshes/left_right_link_base.STL" />
 1937        </geometry>
 1938      </collision>
 1939    </link>
 1940    <joint
 1941      name="left_right_link_base_joint"
 1942      type="fixed">
 1943      <origin
 1944        xyz="0.0125 0.0385 0.107"
 1945        rpy="3.1416 -1.5708 -3.14" />
 1946      <parent
 1947        link="left_gripper_base" />
 1948      <child
 1949        link="left_right_link_base" />
 1950      <axis
 1951        xyz="0 0 0" />
 1952    </joint>
 1953    <link
 1954      name="left_right_driving_link">
 1955      <inertial>
 1956        <origin
 1957          xyz="0.0161464761495926 0.00900457750366667 0.0121998215688557"
 1958          rpy="0 0 0" />
 1959        <mass
 1960          value="0.0154358809141045" />
 1961        <inertia
 1962          ixx="9.16085006535857E-07"
 1963          ixy="-7.18629432517257E-07"
 1964          ixz="-1.67339681174534E-13"
 1965          iyy="1.6550380435866E-06"
 1966          iyz="-4.77204328884881E-13"
 1967          izz="1.70818172454445E-06" />
 1968      </inertial>
 1969      <visual>
 1970        <origin
 1971          xyz="0 0 0"
 1972          rpy="0 0 0" />
 1973        <geometry>
 1974          <mesh
 1975            filename="meshes/left_right_driving_link.STL" />
 1976        </geometry>
 1977        <material
 1978          name="">
 1979          <color
 1980            rgba="0.2078 0.2078 0.2078 1" />
 1981        </material>
 1982      </visual>
 1983      <collision>
 1984        <origin
 1985          xyz="0 0 0"
 1986          rpy="0 0 0" />
 1987        <geometry>
 1988          <mesh
 1989            filename="meshes/left_right_driving_link.STL" />
 1990        </geometry>
 1991      </collision>
 1992    </link>
 1993    <joint
 1994      name="left_gripper_joint"
 1995      type="revolute">
 1996      <origin
 1997        xyz="0 0 0"
 1998        rpy="0 0 0" />
 1999      <parent
 2000        link="left_right_link_base" />
 2001      <child
 2002        link="left_right_driving_link" />
 2003      <axis
 2004        xyz="0 0 -1" />
 2005      <limit
 2006        lower="0"
 2007        upper="1.155"
 2008        effort="1"
 2009        velocity="2" />
 2010    </joint>
 2011    <link
 2012      name="left_right_finger">
 2013      <inertial>
 2014        <origin
 2015          xyz="0.0212655118950936 0.000625334709415219 0.00899998120382246"
 2016          rpy="0 0 0" />
 2017        <mass
 2018          value="0.0184822323580201" />
 2019        <inertia
 2020          ixx="6.68420231261452E-07"
 2021          ixy="4.67248050856333E-07"
 2022          ixz="-4.42907600340305E-12"
 2023          iyy="3.27351884923415E-06"
 2024          iyz="1.68106979978565E-12"
 2025          izz="3.15895357976903E-06" />
 2026      </inertial>
 2027      <visual>
 2028        <origin
 2029          xyz="0 0 0"
 2030          rpy="0 0 0" />
 2031        <geometry>
 2032          <mesh
 2033            filename="meshes/left_right_finger.STL" />
 2034        </geometry>
 2035        <material
 2036          name="">
 2037          <color
 2038            rgba="0.2078 0.2078 0.2078 1" />
 2039        </material>
 2040      </visual>
 2041      <collision>
 2042        <origin
 2043          xyz="0 0 0"
 2044          rpy="0 0 0" />
 2045        <geometry>
 2046          <mesh
 2047            filename="meshes/left_right_finger.STL" />
 2048        </geometry>
 2049      </collision>
 2050    </link>
 2051    <joint
 2052      name="left_right_finger_joint"
 2053      type="revolute">
 2054      <origin
 2055        xyz="0.035855 0.021873 0.0035"
 2056        rpy="0 0 0" />
 2057      <parent
 2058        link="left_right_driving_link" />
 2059      <child
 2060        link="left_right_finger" />
 2061      <axis
 2062        xyz="0 0 1" />
 2063      <limit
 2064        lower="0"
 2065        upper="1.155"
 2066        effort="1"
 2067        velocity="2" />
 2068      <mimic
 2069          joint="left_gripper_joint"
 2070          multiplier="1"
 2071          offset="0" />
 2072    </joint>
 2073    <link
 2074      name="left_right_finger_force_sensor">
 2075      <inertial>
 2076        <origin
 2077          xyz="-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515"
 2078          rpy="0 0 0" />
 2079        <mass
 2080          value="0.00521346466188327" />
 2081        <inertia
 2082          ixx="2.07500481816345E-07"
 2083          ixy="1.15220021810815E-10"
 2084          ixz="-1.41599328099847E-09"
 2085          iyy="8.20750081489858E-07"
 2086          iyz="3.76746588865964E-11"
 2087          izz="1.01234830330278E-06" />
 2088      </inertial>
 2089      <visual>
 2090        <origin
 2091          xyz="0 0 0"
 2092          rpy="0 0 0" />
 2093        <geometry>
 2094          <mesh
 2095            filename="meshes/left_right_finger_force_sensor.STL" />
 2096        </geometry>
 2097        <material
 2098          name="">
 2099          <color
 2100            rgba="0.2078 0.2078 0.2078 1" />
 2101        </material>
 2102      </visual>
 2103      <collision>
 2104        <origin
 2105          xyz="0 0 0"
 2106          rpy="0 0 0" />
 2107        <geometry>
 2108          <mesh
 2109            filename="meshes/left_right_finger_force_sensor.STL" />
 2110        </geometry>
 2111      </collision>
 2112    </link>
 2113    <joint
 2114      name="left_right_finger_force_sensor_joint"
 2115      type="fixed">
 2116      <origin
 2117        xyz="0.024225 -0.0145 0.009"
 2118        rpy="-1.5708 0 0" />
 2119      <parent
 2120        link="left_right_finger" />
 2121      <child
 2122        link="left_right_finger_force_sensor" />
 2123      <axis
 2124        xyz="0 0 0" />
 2125    </joint>
 2126    <link
 2127      name="left_left_link_base">
 2128      <inertial>
 2129        <origin
 2130          xyz="-1.2490009027033E-16 9.0205620750794E-17 0.0125"
 2131          rpy="0 0 0" />
 2132        <mass
 2133          value="0.00131386586306608" />
 2134        <inertia
 2135          ixx="6.52699410507909E-08"
 2136          ixy="-1.07586221676685E-26"
 2137          ixz="-1.57099934680936E-25"
 2138          iyy="6.52699410507909E-08"
 2139          iyz="-4.21829680382917E-24"
 2140          izz="1.46158303311816E-09" />
 2141      </inertial>
 2142      <visual>
 2143        <origin
 2144          xyz="0 0 0"
 2145          rpy="0 0 0" />
 2146        <geometry>
 2147          <mesh
 2148            filename="meshes/left_left_link_base.STL" />
 2149        </geometry>
 2150        <material
 2151          name="">
 2152          <color
 2153            rgba="0.2078 0.2078 0.2078 1" />
 2154        </material>
 2155      </visual>
 2156      <collision>
 2157        <origin
 2158          xyz="0 0 0"
 2159          rpy="0 0 0" />
 2160        <geometry>
 2161          <mesh
 2162            filename="meshes/left_left_link_base.STL" />
 2163        </geometry>
 2164      </collision>
 2165    </link>
 2166    <joint
 2167      name="left_left_link_base_joint"
 2168      type="fixed">
 2169      <origin
 2170        xyz="0.0125 -0.0385 0.107"
 2171        rpy="3.1416 -1.5708 -3.14" />
 2172      <parent
 2173        link="left_gripper_base" />
 2174      <child
 2175        link="left_left_link_base" />
 2176      <axis
 2177        xyz="0 0 0" />
 2178    </joint>
 2179    <link
 2180      name="left_left_driving_link">
 2181      <inertial>
 2182        <origin
 2183          xyz="0.0153030336563716 -0.00845384759330391 0.012300993751247"
 2184          rpy="0 0 0" />
 2185        <mass
 2186          value="0.0148023924454544" />
 2187        <inertia
 2188          ixx="9.04762302366458E-07"
 2189          ixy="7.18629432517259E-07"
 2190          ixz="1.67339680831649E-13"
 2191          iyy="1.64371533941719E-06"
 2192          iyz="-4.77204328513854E-13"
 2193          izz="1.70695896791798E-06" />
 2194      </inertial>
 2195      <visual>
 2196        <origin
 2197          xyz="0 0 0"
 2198          rpy="0 0 0" />
 2199        <geometry>
 2200          <mesh
 2201            filename="meshes/left_left_driving_link.STL" />
 2202        </geometry>
 2203        <material
 2204          name="">
 2205          <color
 2206            rgba="0.2078 0.2078 0.2078 1" />
 2207        </material>
 2208      </visual>
 2209      <collision>
 2210        <origin
 2211          xyz="0 0 0"
 2212          rpy="0 0 0" />
 2213        <geometry>
 2214          <mesh
 2215            filename="meshes/left_left_driving_link.STL" />
 2216        </geometry>
 2217      </collision>
 2218    </link>
 2219    <joint
 2220      name="left_left_driving_link_joint"
 2221      type="revolute">
 2222      <origin
 2223        xyz="0 0 0"
 2224        rpy="0 0 0" />
 2225      <parent
 2226        link="left_left_link_base" />
 2227      <child
 2228        link="left_left_driving_link" />
 2229      <axis
 2230        xyz="0 0 1" />
 2231      <limit
 2232        lower="0"
 2233        upper="1.155"
 2234        effort="1"
 2235        velocity="2" />
 2236      <mimic
 2237          joint="left_gripper_joint"
 2238          multiplier="1"
 2239          offset="0" />
 2240    </joint>
 2241    <link
 2242      name="left_left_finger">
 2243      <inertial>
 2244        <origin
 2245          xyz="0.0212655075308553 -0.000625333544549231 0.00900001879617756"
 2246          rpy="0 0 0" />
 2247        <mass
 2248          value="0.0184822323580201" />
 2249        <inertia
 2250          ixx="6.68420231261457E-07"
 2251          ixy="-4.67248050856344E-07"
 2252          ixz="4.42907600362128E-12"
 2253          iyy="3.27351884923415E-06"
 2254          iyz="1.68106979977701E-12"
 2255          izz="3.15895357976903E-06" />
 2256      </inertial>
 2257      <visual>
 2258        <origin
 2259          xyz="0 0 0"
 2260          rpy="0 0 0" />
 2261        <geometry>
 2262          <mesh
 2263            filename="meshes/left_left_finger.STL" />
 2264        </geometry>
 2265        <material
 2266          name="">
 2267          <color
 2268            rgba="0.2078 0.2078 0.2078 1" />
 2269        </material>
 2270      </visual>
 2271      <collision>
 2272        <origin
 2273          xyz="0 0 0"
 2274          rpy="0 0 0" />
 2275        <geometry>
 2276          <mesh
 2277            filename="meshes/left_left_finger.STL" />
 2278        </geometry>
 2279      </collision>
 2280    </link>
 2281    <joint
 2282      name="left_left_finger_joint"
 2283      type="revolute">
 2284      <origin
 2285        xyz="0.035855 -0.021873 0.0035"
 2286        rpy="0 0 0" />
 2287      <parent
 2288        link="left_left_driving_link" />
 2289      <child
 2290        link="left_left_finger" />
 2291      <axis
 2292        xyz="0 0 -1" />
 2293      <limit
 2294        lower="0"
 2295        upper="1.155"
 2296        effort="1"
 2297        velocity="2" />
 2298      <mimic
 2299          joint="left_left_driving_link_joint"
 2300          multiplier="1"
 2301          offset="0" />
 2302    </joint>
 2303    <link
 2304      name="left_left_finger_force_sensor">
 2305      <inertial>
 2306        <origin
 2307          xyz="-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947"
 2308          rpy="0 0 0" />
 2309        <mass
 2310          value="0.00521346466188326" />
 2311        <inertia
 2312          ixx="2.07500481816345E-07"
 2313          ixy="1.1522002181286E-10"
 2314          ixz="-1.41599328099777E-09"
 2315          iyy="8.20750081489856E-07"
 2316          iyz="3.76746588865185E-11"
 2317          izz="1.01234830330278E-06" />
 2318      </inertial>
 2319      <visual>
 2320        <origin
 2321          xyz="0 0 0"
 2322          rpy="0 0 0" />
 2323        <geometry>
 2324          <mesh
 2325            filename="meshes/left_left_finger_force_sensor.STL" />
 2326        </geometry>
 2327        <material
 2328          name="">
 2329          <color
 2330            rgba="0.2078 0.2078 0.2078 1" />
 2331        </material>
 2332      </visual>
 2333      <collision>
 2334        <origin
 2335          xyz="0 0 0"
 2336          rpy="0 0 0" />
 2337        <geometry>
 2338          <mesh
 2339            filename="meshes/left_left_finger_force_sensor.STL" />
 2340        </geometry>
 2341      </collision>
 2342    </link>
 2343    <joint
 2344      name="left_left_finger_force_sensor_joint"
 2345      type="fixed">
 2346      <origin
 2347        xyz="0.024225 0.0145 0.009"
 2348        rpy="1.5708 0 0" />
 2349      <parent
 2350        link="left_left_finger" />
 2351      <child
 2352        link="left_left_finger_force_sensor" />
 2353      <axis
 2354        xyz="0 0 0" />
 2355    </joint>
 2356  
 2357    <link
 2358      name="left_right_follower_base">
 2359      <inertial>
 2360        <origin
 2361          xyz="-1.38777878078145E-16 8.32667268468867E-17 0.0125"
 2362          rpy="0 0 0" />
 2363        <mass
 2364          value="0.00131386586306608" />
 2365        <inertia
 2366          ixx="6.52699410507909E-08"
 2367          ixy="-8.42049410957122E-27"
 2368          ixz="-4.41612817112238E-24"
 2369          iyy="6.52699410507909E-08"
 2370          iyz="6.21965430846363E-24"
 2371          izz="1.46158303311816E-09" />
 2372      </inertial>
 2373      <visual>
 2374        <origin
 2375          xyz="0 0 0"
 2376          rpy="0 0 0" />
 2377        <geometry>
 2378          <mesh
 2379            filename="meshes/left_right_follower_base.STL" />
 2380        </geometry>
 2381        <material
 2382          name="">
 2383          <color
 2384            rgba="0.2078 0.2078 0.2078 1" />
 2385        </material>
 2386      </visual>
 2387      <collision>
 2388        <origin
 2389          xyz="0 0 0"
 2390          rpy="0 0 0" />
 2391        <geometry>
 2392          <mesh
 2393            filename="meshes/left_right_follower_base.STL" />
 2394        </geometry>
 2395      </collision>
 2396    </link>
 2397    <joint
 2398      name="left_right_follower_base_joint"
 2399      type="fixed">
 2400      <origin
 2401        xyz="0.0125 0.0495 0.105"
 2402        rpy="3.1416 -1.5708 -3.14" />
 2403      <parent
 2404        link="left_gripper_base" />
 2405      <child
 2406        link="left_right_follower_base" />
 2407      <axis
 2408        xyz="0 0 0" />
 2409    </joint>
 2410    <link
 2411      name="left_right_follower_link">
 2412      <inertial>
 2413        <origin
 2414          xyz="0.0156768196643144 0.00956362585432053 0.0118639367972275"
 2415          rpy="0 0 0" />
 2416        <mass
 2417          value="0.00711417065199371" />
 2418        <inertia
 2419          ixx="6.6998047400914E-07"
 2420          ixy="-6.0452828667735E-07"
 2421          ixz="-1.44701689181414E-10"
 2422          iyy="1.29213312630169E-06"
 2423          iyz="-8.86511562843755E-11"
 2424          izz="1.40646689564264E-06" />
 2425      </inertial>
 2426      <visual>
 2427        <origin
 2428          xyz="0 0 0"
 2429          rpy="0 0 0" />
 2430        <geometry>
 2431          <mesh
 2432            filename="meshes/left_right_follower_link.STL" />
 2433        </geometry>
 2434        <material
 2435          name="">
 2436          <color
 2437            rgba="0.2078 0.2078 0.2078 1" />
 2438        </material>
 2439      </visual>
 2440      <collision>
 2441        <origin
 2442          xyz="0 0 0"
 2443          rpy="0 0 0" />
 2444        <geometry>
 2445          <mesh
 2446            filename="meshes/left_right_follower_link.STL" />
 2447        </geometry>
 2448      </collision>
 2449    </link>
 2450    <joint
 2451      name="left_right_follower_link_joint"
 2452      type="revolute">
 2453      <origin
 2454        xyz="0 0 0"
 2455        rpy="0 0 0" />
 2456      <parent
 2457        link="left_right_follower_base" />
 2458      <child
 2459        link="left_right_follower_link" />
 2460      <axis
 2461        xyz="0 0 -1" />
 2462      <limit
 2463        lower="0"
 2464        upper="1.155"
 2465        effort="1"
 2466        velocity="2" />
 2467      <mimic
 2468          joint="left_gripper_joint"
 2469          multiplier="1"
 2470          offset="0" />
 2471    </joint>
 2472    <link
 2473      name="left_left_follower_base">
 2474      <inertial>
 2475        <origin
 2476          xyz="-1.11022302462516E-16 9.71445146547012E-17 0.0125"
 2477          rpy="0 0 0" />
 2478        <mass
 2479          value="0.00131386586306608" />
 2480        <inertia
 2481          ixx="6.52699410507909E-08"
 2482          ixy="-5.43271265229899E-26"
 2483          ixz="4.56135752872843E-24"
 2484          iyy="6.52699410507909E-08"
 2485          iyz="1.28521046604231E-25"
 2486          izz="1.46158303311816E-09" />
 2487      </inertial>
 2488      <visual>
 2489        <origin
 2490          xyz="0 0 0"
 2491          rpy="0 0 0" />
 2492        <geometry>
 2493          <mesh
 2494            filename="meshes/left_left_follower_base.STL" />
 2495        </geometry>
 2496        <material
 2497          name="">
 2498          <color
 2499            rgba="0.2078 0.2078 0.2078 1" />
 2500        </material>
 2501      </visual>
 2502      <collision>
 2503        <origin
 2504          xyz="0 0 0"
 2505          rpy="0 0 0" />
 2506        <geometry>
 2507          <mesh
 2508            filename="meshes/left_left_follower_base.STL" />
 2509        </geometry>
 2510      </collision>
 2511    </link>
 2512    <joint
 2513      name="left_left_follower_base_joint"
 2514      type="fixed">
 2515      <origin
 2516        xyz="0.0125 -0.0495 0.105"
 2517        rpy="3.1416 -1.5708 -3.14" />
 2518      <parent
 2519        link="left_gripper_base" />
 2520      <child
 2521        link="left_left_follower_base" />
 2522      <axis
 2523        xyz="0 0 0" />
 2524    </joint>
 2525    <link
 2526      name="left_left_follower_link">
 2527      <inertial>
 2528        <origin
 2529          xyz="0.0156768196643142 -0.00956362585431919 0.0118525785611193"
 2530          rpy="0 0 0" />
 2531        <mass
 2532          value="0.0071141706519937" />
 2533        <inertia
 2534          ixx="6.69980474009144E-07"
 2535          ixy="6.04528286677352E-07"
 2536          ixz="1.44701689178541E-10"
 2537          iyy="1.29213312630168E-06"
 2538          iyz="-8.86511562830393E-11"
 2539          izz="1.40646689564264E-06" />
 2540      </inertial>
 2541      <visual>
 2542        <origin
 2543          xyz="0 0 0"
 2544          rpy="0 0 0" />
 2545        <geometry>
 2546          <mesh
 2547            filename="meshes/left_left_follower_link.STL" />
 2548        </geometry>
 2549        <material
 2550          name="">
 2551          <color
 2552            rgba="0.2078 0.2078 0.2078 1" />
 2553        </material>
 2554      </visual>
 2555      <collision>
 2556        <origin
 2557          xyz="0 0 0"
 2558          rpy="0 0 0" />
 2559        <geometry>
 2560          <mesh
 2561            filename="meshes/left_left_follower_link.STL" />
 2562        </geometry>
 2563      </collision>
 2564    </link>
 2565    <joint
 2566      name="left_left_follower_link_joint"
 2567      type="revolute">
 2568      <origin
 2569        xyz="0 0 0"
 2570        rpy="0 0 0" />
 2571      <parent
 2572        link="left_left_follower_base" />
 2573      <child
 2574        link="left_left_follower_link" />
 2575      <axis
 2576        xyz="0 0 1" />
 2577      <limit
 2578        lower="0"
 2579        upper="1.155"
 2580        effort="1"
 2581        velocity="2" />
 2582      <mimic
 2583          joint="left_gripper_joint"
 2584          multiplier="1"
 2585          offset="0" />
 2586    </joint>
 2587  
 2588  
 2589  
 2590  
 2591  
 2592  
 2593  
 2594  
 2595  
 2596  
 2597  
 2598  
 2599   <link
 2600      name="right_gripper_base">
 2601      <inertial>
 2602        <origin
 2603          xyz="-0.000214158460654316 0.000292195841677967 0.0609105681630206"
 2604          rpy="0 0 0" />
 2605        <mass
 2606          value="0.211249914740315" />
 2607        <inertia
 2608          ixx="0.000212280073154038"
 2609          ixy="8.10414731017222E-09"
 2610          ixz="-3.03276409122901E-07"
 2611          iyy="0.000158008587819615"
 2612          iyz="-8.05585795915661E-08"
 2613          izz="5.95883987132076E-05" />
 2614      </inertial>
 2615      <visual>
 2616        <origin
 2617          xyz="0 0 0"
 2618          rpy="0 0 0" />
 2619        <geometry>
 2620          <mesh
 2621            filename="meshes/right_gripper_base.STL" />
 2622        </geometry>
 2623        <material
 2624          name="">
 2625          <color
 2626            rgba="0.2078 0.2078 0.2078 1" />
 2627        </material>
 2628      </visual>
 2629      <collision>
 2630        <origin
 2631          xyz="0 0 0"
 2632          rpy="0 0 0" />
 2633        <geometry>
 2634          <mesh
 2635            filename="meshes/right_gripper_base.STL" />
 2636        </geometry>
 2637      </collision>
 2638    </link>
 2639  <joint
 2640      name="right_gripper_base_joint"
 2641      type="fixed">
 2642      <origin
 2643        xyz="0 -0.065 0"
 2644        rpy="1.5708 0 0" />
 2645      <parent
 2646        link="right_wrist_roll_link" />
 2647      <child
 2648        link="right_gripper_base" />
 2649      <axis
 2650        xyz="0 0 0" />
 2651    </joint>
 2652  
 2653  
 2654  
 2655  
 2656  
 2657  
 2658  
 2659    <link
 2660      name="right_right_link_base">
 2661      <inertial>
 2662        <origin
 2663          xyz="-1.38777878078145E-16 9.71445146547012E-17 0.0125"
 2664          rpy="0 0 0" />
 2665        <mass
 2666          value="0.00131386586306608" />
 2667        <inertia
 2668          ixx="6.52699410507909E-08"
 2669          ixy="3.77362781412552E-27"
 2670          ixz="1.11115498195504E-25"
 2671          iyy="6.52699410507909E-08"
 2672          iyz="-5.25640148790293E-24"
 2673          izz="1.46158303311816E-09" />
 2674      </inertial>
 2675      <visual>
 2676        <origin
 2677          xyz="0 0 0"
 2678          rpy="0 0 0" />
 2679        <geometry>
 2680          <mesh
 2681            filename="meshes/right_right_link_base.STL" />
 2682        </geometry>
 2683        <material
 2684          name="">
 2685          <color
 2686            rgba="0.2078 0.2078 0.2078 1" />
 2687        </material>
 2688      </visual>
 2689      <collision>
 2690        <origin
 2691          xyz="0 0 0"
 2692          rpy="0 0 0" />
 2693        <geometry>
 2694          <mesh
 2695            filename="meshes/right_right_link_base.STL" />
 2696        </geometry>
 2697      </collision>
 2698    </link>
 2699    <joint
 2700      name="right_right_link_base_joint"
 2701      type="fixed">
 2702      <origin
 2703        xyz="0.0125 0.0385 0.107"
 2704        rpy="3.1416 -1.5708 -3.14" />
 2705      <parent
 2706        link="right_gripper_base" />
 2707      <child
 2708        link="right_right_link_base" />
 2709      <axis
 2710        xyz="0 0 0" />
 2711    </joint>
 2712    <link
 2713      name="right_right_driving_link">
 2714      <inertial>
 2715        <origin
 2716          xyz="0.0161464761495926 0.00900457750366667 0.0121998215688557"
 2717          rpy="0 0 0" />
 2718        <mass
 2719          value="0.0154358809141045" />
 2720        <inertia
 2721          ixx="9.16085006535857E-07"
 2722          ixy="-7.18629432517257E-07"
 2723          ixz="-1.67339681174534E-13"
 2724          iyy="1.6550380435866E-06"
 2725          iyz="-4.77204328884881E-13"
 2726          izz="1.70818172454445E-06" />
 2727      </inertial>
 2728      <visual>
 2729        <origin
 2730          xyz="0 0 0"
 2731          rpy="0 0 0" />
 2732        <geometry>
 2733          <mesh
 2734            filename="meshes/right_right_driving_link.STL" />
 2735        </geometry>
 2736        <material
 2737          name="">
 2738          <color
 2739            rgba="0.2078 0.2078 0.2078 1" />
 2740        </material>
 2741      </visual>
 2742      <collision>
 2743        <origin
 2744          xyz="0 0 0"
 2745          rpy="0 0 0" />
 2746        <geometry>
 2747          <mesh
 2748            filename="meshes/right_right_driving_link.STL" />
 2749        </geometry>
 2750      </collision>
 2751    </link>
 2752    <joint
 2753      name="right_gripper_joint"
 2754      type="revolute">
 2755      <origin
 2756        xyz="0 0 0"
 2757        rpy="0 0 0" />
 2758      <parent
 2759        link="right_right_link_base" />
 2760      <child
 2761        link="right_right_driving_link" />
 2762      <axis
 2763        xyz="0 0 -1" />
 2764      <limit
 2765        lower="0"
 2766        upper="1.155"
 2767        effort="1"
 2768        velocity="2" />
 2769    </joint>
 2770    <link
 2771      name="right_right_finger">
 2772      <inertial>
 2773        <origin
 2774          xyz="0.0212655118950936 0.000625334709415219 0.00899998120382246"
 2775          rpy="0 0 0" />
 2776        <mass
 2777          value="0.0184822323580201" />
 2778        <inertia
 2779          ixx="6.68420231261452E-07"
 2780          ixy="4.67248050856333E-07"
 2781          ixz="-4.42907600340305E-12"
 2782          iyy="3.27351884923415E-06"
 2783          iyz="1.68106979978565E-12"
 2784          izz="3.15895357976903E-06" />
 2785      </inertial>
 2786      <visual>
 2787        <origin
 2788          xyz="0 0 0"
 2789          rpy="0 0 0" />
 2790        <geometry>
 2791          <mesh
 2792            filename="meshes/right_right_finger.STL" />
 2793        </geometry>
 2794        <material
 2795          name="">
 2796          <color
 2797            rgba="0.2078 0.2078 0.2078 1" />
 2798        </material>
 2799      </visual>
 2800      <collision>
 2801        <origin
 2802          xyz="0 0 0"
 2803          rpy="0 0 0" />
 2804        <geometry>
 2805          <mesh
 2806            filename="meshes/right_right_finger.STL" />
 2807        </geometry>
 2808      </collision>
 2809    </link>
 2810    <joint
 2811      name="right_right_finger_joint"
 2812      type="revolute">
 2813      <origin
 2814        xyz="0.035855 0.021873 0.0035"
 2815        rpy="0 0 0" />
 2816      <parent
 2817        link="right_right_driving_link" />
 2818      <child
 2819        link="right_right_finger" />
 2820      <axis
 2821        xyz="0 0 1" />
 2822      <limit
 2823        lower="0"
 2824        upper="1.155"
 2825        effort="1"
 2826        velocity="2" />
 2827      <mimic
 2828          joint="right_gripper_joint"
 2829          multiplier="1"
 2830          offset="0" />
 2831    </joint>
 2832    <link
 2833      name="right_right_finger_force_sensor">
 2834      <inertial>
 2835        <origin
 2836          xyz="-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515"
 2837          rpy="0 0 0" />
 2838        <mass
 2839          value="0.00521346466188327" />
 2840        <inertia
 2841          ixx="2.07500481816345E-07"
 2842          ixy="1.15220021810815E-10"
 2843          ixz="-1.41599328099847E-09"
 2844          iyy="8.20750081489858E-07"
 2845          iyz="3.76746588865964E-11"
 2846          izz="1.01234830330278E-06" />
 2847      </inertial>
 2848      <visual>
 2849        <origin
 2850          xyz="0 0 0"
 2851          rpy="0 0 0" />
 2852        <geometry>
 2853          <mesh
 2854            filename="meshes/right_right_finger_force_sensor.STL" />
 2855        </geometry>
 2856        <material
 2857          name="">
 2858          <color
 2859            rgba="0.2078 0.2078 0.2078 1" />
 2860        </material>
 2861      </visual>
 2862      <collision>
 2863        <origin
 2864          xyz="0 0 0"
 2865          rpy="0 0 0" />
 2866        <geometry>
 2867          <mesh
 2868            filename="meshes/right_right_finger_force_sensor.STL" />
 2869        </geometry>
 2870      </collision>
 2871    </link>
 2872    <joint
 2873      name="right_right_finger_force_sensor_joint"
 2874      type="fixed">
 2875      <origin
 2876        xyz="0.024225 -0.0145 0.009"
 2877        rpy="-1.5708 0 0" />
 2878      <parent
 2879        link="right_right_finger" />
 2880      <child
 2881        link="right_right_finger_force_sensor" />
 2882      <axis
 2883        xyz="0 0 0" />
 2884    </joint>
 2885    <link
 2886      name="right_left_link_base">
 2887      <inertial>
 2888        <origin
 2889          xyz="-1.2490009027033E-16 9.0205620750794E-17 0.0125"
 2890          rpy="0 0 0" />
 2891        <mass
 2892          value="0.00131386586306608" />
 2893        <inertia
 2894          ixx="6.52699410507909E-08"
 2895          ixy="-1.07586221676685E-26"
 2896          ixz="-1.57099934680936E-25"
 2897          iyy="6.52699410507909E-08"
 2898          iyz="-4.21829680382917E-24"
 2899          izz="1.46158303311816E-09" />
 2900      </inertial>
 2901      <visual>
 2902        <origin
 2903          xyz="0 0 0"
 2904          rpy="0 0 0" />
 2905        <geometry>
 2906          <mesh
 2907            filename="meshes/right_left_link_base.STL" />
 2908        </geometry>
 2909        <material
 2910          name="">
 2911          <color
 2912            rgba="0.2078 0.2078 0.2078 1" />
 2913        </material>
 2914      </visual>
 2915      <collision>
 2916        <origin
 2917          xyz="0 0 0"
 2918          rpy="0 0 0" />
 2919        <geometry>
 2920          <mesh
 2921            filename="meshes/right_left_link_base.STL" />
 2922        </geometry>
 2923      </collision>
 2924    </link>
 2925    <joint
 2926      name="right_left_link_base_joint"
 2927      type="fixed">
 2928      <origin
 2929        xyz="0.0125 -0.0385 0.107"
 2930        rpy="3.1416 -1.5708 -3.14" />
 2931      <parent
 2932        link="right_gripper_base" />
 2933      <child
 2934        link="right_left_link_base" />
 2935      <axis
 2936        xyz="0 0 0" />
 2937    </joint>
 2938    <link
 2939      name="right_left_driving_link">
 2940      <inertial>
 2941        <origin
 2942          xyz="0.0153030336563716 -0.00845384759330391 0.012300993751247"
 2943          rpy="0 0 0" />
 2944        <mass
 2945          value="0.0148023924454544" />
 2946        <inertia
 2947          ixx="9.04762302366458E-07"
 2948          ixy="7.18629432517259E-07"
 2949          ixz="1.67339680831649E-13"
 2950          iyy="1.64371533941719E-06"
 2951          iyz="-4.77204328513854E-13"
 2952          izz="1.70695896791798E-06" />
 2953      </inertial>
 2954      <visual>
 2955        <origin
 2956          xyz="0 0 0"
 2957          rpy="0 0 0" />
 2958        <geometry>
 2959          <mesh
 2960            filename="meshes/right_left_driving_link.STL" />
 2961        </geometry>
 2962        <material
 2963          name="">
 2964          <color
 2965            rgba="0.2078 0.2078 0.2078 1" />
 2966        </material>
 2967      </visual>
 2968      <collision>
 2969        <origin
 2970          xyz="0 0 0"
 2971          rpy="0 0 0" />
 2972        <geometry>
 2973          <mesh
 2974            filename="meshes/right_left_driving_link.STL" />
 2975        </geometry>
 2976      </collision>
 2977    </link>
 2978    <joint
 2979      name="right_left_driving_link_joint"
 2980      type="revolute">
 2981      <origin
 2982        xyz="0 0 0"
 2983        rpy="0 0 0" />
 2984      <parent
 2985        link="right_left_link_base" />
 2986      <child
 2987        link="right_left_driving_link" />
 2988      <axis
 2989        xyz="0 0 1" />
 2990      <limit
 2991        lower="0"
 2992        upper="1.155"
 2993        effort="1"
 2994        velocity="2" />
 2995      <mimic
 2996          joint="right_gripper_joint"
 2997          multiplier="1"
 2998          offset="0" />
 2999    </joint>
 3000    <link
 3001      name="right_left_finger">
 3002      <inertial>
 3003        <origin
 3004          xyz="0.0212655075308553 -0.000625333544549231 0.00900001879617756"
 3005          rpy="0 0 0" />
 3006        <mass
 3007          value="0.0184822323580201" />
 3008        <inertia
 3009          ixx="6.68420231261457E-07"
 3010          ixy="-4.67248050856344E-07"
 3011          ixz="4.42907600362128E-12"
 3012          iyy="3.27351884923415E-06"
 3013          iyz="1.68106979977701E-12"
 3014          izz="3.15895357976903E-06" />
 3015      </inertial>
 3016      <visual>
 3017        <origin
 3018          xyz="0 0 0"
 3019          rpy="0 0 0" />
 3020        <geometry>
 3021          <mesh
 3022            filename="meshes/right_left_finger.STL" />
 3023        </geometry>
 3024        <material
 3025          name="">
 3026          <color
 3027            rgba="0.2078 0.2078 0.2078 1" />
 3028        </material>
 3029      </visual>
 3030      <collision>
 3031        <origin
 3032          xyz="0 0 0"
 3033          rpy="0 0 0" />
 3034        <geometry>
 3035          <mesh
 3036            filename="meshes/right_left_finger.STL" />
 3037        </geometry>
 3038      </collision>
 3039    </link>
 3040    <joint
 3041      name="right_left_finger_joint"
 3042      type="revolute">
 3043      <origin
 3044        xyz="0.035855 -0.021873 0.0035"
 3045        rpy="0 0 0" />
 3046      <parent
 3047        link="right_left_driving_link" />
 3048      <child
 3049        link="right_left_finger" />
 3050      <axis
 3051        xyz="0 0 -1" />
 3052      <limit
 3053        lower="0"
 3054        upper="1.155"
 3055        effort="1"
 3056        velocity="2" />
 3057      <mimic
 3058          joint="right_left_driving_link_joint"
 3059          multiplier="1"
 3060          offset="0" />
 3061    </joint>
 3062    <link
 3063      name="right_left_finger_force_sensor">
 3064      <inertial>
 3065        <origin
 3066          xyz="-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947"
 3067          rpy="0 0 0" />
 3068        <mass
 3069          value="0.00521346466188326" />
 3070        <inertia
 3071          ixx="2.07500481816345E-07"
 3072          ixy="1.1522002181286E-10"
 3073          ixz="-1.41599328099777E-09"
 3074          iyy="8.20750081489856E-07"
 3075          iyz="3.76746588865185E-11"
 3076          izz="1.01234830330278E-06" />
 3077      </inertial>
 3078      <visual>
 3079        <origin
 3080          xyz="0 0 0"
 3081          rpy="0 0 0" />
 3082        <geometry>
 3083          <mesh
 3084            filename="meshes/right_left_finger_force_sensor.STL" />
 3085        </geometry>
 3086        <material
 3087          name="">
 3088          <color
 3089            rgba="0.2078 0.2078 0.2078 1" />
 3090        </material>
 3091      </visual>
 3092      <collision>
 3093        <origin
 3094          xyz="0 0 0"
 3095          rpy="0 0 0" />
 3096        <geometry>
 3097          <mesh
 3098            filename="meshes/right_left_finger_force_sensor.STL" />
 3099        </geometry>
 3100      </collision>
 3101    </link>
 3102    <joint
 3103      name="right_left_finger_force_sensor_joint"
 3104      type="fixed">
 3105      <origin
 3106        xyz="0.024225 0.0145 0.009"
 3107        rpy="1.5708 0 0" />
 3108      <parent
 3109        link="right_left_finger" />
 3110      <child
 3111        link="right_left_finger_force_sensor" />
 3112      <axis
 3113        xyz="0 0 0" />
 3114    </joint>
 3115  
 3116    <link
 3117      name="right_right_follower_base">
 3118      <inertial>
 3119        <origin
 3120          xyz="-1.38777878078145E-16 8.32667268468867E-17 0.0125"
 3121          rpy="0 0 0" />
 3122        <mass
 3123          value="0.00131386586306608" />
 3124        <inertia
 3125          ixx="6.52699410507909E-08"
 3126          ixy="-8.42049410957122E-27"
 3127          ixz="-4.41612817112238E-24"
 3128          iyy="6.52699410507909E-08"
 3129          iyz="6.21965430846363E-24"
 3130          izz="1.46158303311816E-09" />
 3131      </inertial>
 3132      <visual>
 3133        <origin
 3134          xyz="0 0 0"
 3135          rpy="0 0 0" />
 3136        <geometry>
 3137          <mesh
 3138            filename="meshes/right_right_follower_base.STL" />
 3139        </geometry>
 3140        <material
 3141          name="">
 3142          <color
 3143            rgba="0.2078 0.2078 0.2078 1" />
 3144        </material>
 3145      </visual>
 3146      <collision>
 3147        <origin
 3148          xyz="0 0 0"
 3149          rpy="0 0 0" />
 3150        <geometry>
 3151          <mesh
 3152            filename="meshes/right_right_follower_base.STL" />
 3153        </geometry>
 3154      </collision>
 3155    </link>
 3156    <joint
 3157      name="right_right_follower_base_joint"
 3158      type="fixed">
 3159      <origin
 3160        xyz="0.0125 0.0495 0.105"
 3161        rpy="3.1416 -1.5708 -3.14" />
 3162      <parent
 3163        link="right_gripper_base" />
 3164      <child
 3165        link="right_right_follower_base" />
 3166      <axis
 3167        xyz="0 0 0" />
 3168    </joint>
 3169    <link
 3170      name="right_right_follower_link">
 3171      <inertial>
 3172        <origin
 3173          xyz="0.0156768196643144 0.00956362585432053 0.0118639367972275"
 3174          rpy="0 0 0" />
 3175        <mass
 3176          value="0.00711417065199371" />
 3177        <inertia
 3178          ixx="6.6998047400914E-07"
 3179          ixy="-6.0452828667735E-07"
 3180          ixz="-1.44701689181414E-10"
 3181          iyy="1.29213312630169E-06"
 3182          iyz="-8.86511562843755E-11"
 3183          izz="1.40646689564264E-06" />
 3184      </inertial>
 3185      <visual>
 3186        <origin
 3187          xyz="0 0 0"
 3188          rpy="0 0 0" />
 3189        <geometry>
 3190          <mesh
 3191            filename="meshes/right_right_follower_link.STL" />
 3192        </geometry>
 3193        <material
 3194          name="">
 3195          <color
 3196            rgba="0.2078 0.2078 0.2078 1" />
 3197        </material>
 3198      </visual>
 3199      <collision>
 3200        <origin
 3201          xyz="0 0 0"
 3202          rpy="0 0 0" />
 3203        <geometry>
 3204          <mesh
 3205            filename="meshes/right_right_follower_link.STL" />
 3206        </geometry>
 3207      </collision>
 3208    </link>
 3209    <joint
 3210      name="right_right_follower_link_joint"
 3211      type="revolute">
 3212      <origin
 3213        xyz="0 0 0"
 3214        rpy="0 0 0" />
 3215      <parent
 3216        link="right_right_follower_base" />
 3217      <child
 3218        link="right_right_follower_link" />
 3219      <axis
 3220        xyz="0 0 -1" />
 3221      <limit
 3222        lower="0"
 3223        upper="1.155"
 3224        effort="1"
 3225        velocity="2" />
 3226      <mimic
 3227          joint="right_gripper_joint"
 3228          multiplier="1"
 3229          offset="0" />
 3230    </joint>
 3231    <link
 3232      name="right_left_follower_base">
 3233      <inertial>
 3234        <origin
 3235          xyz="-1.11022302462516E-16 9.71445146547012E-17 0.0125"
 3236          rpy="0 0 0" />
 3237        <mass
 3238          value="0.00131386586306608" />
 3239        <inertia
 3240          ixx="6.52699410507909E-08"
 3241          ixy="-5.43271265229899E-26"
 3242          ixz="4.56135752872843E-24"
 3243          iyy="6.52699410507909E-08"
 3244          iyz="1.28521046604231E-25"
 3245          izz="1.46158303311816E-09" />
 3246      </inertial>
 3247      <visual>
 3248        <origin
 3249          xyz="0 0 0"
 3250          rpy="0 0 0" />
 3251        <geometry>
 3252          <mesh
 3253            filename="meshes/right_left_follower_base.STL" />
 3254        </geometry>
 3255        <material
 3256          name="">
 3257          <color
 3258            rgba="0.2078 0.2078 0.2078 1" />
 3259        </material>
 3260      </visual>
 3261      <collision>
 3262        <origin
 3263          xyz="0 0 0"
 3264          rpy="0 0 0" />
 3265        <geometry>
 3266          <mesh
 3267            filename="meshes/right_left_follower_base.STL" />
 3268        </geometry>
 3269      </collision>
 3270    </link>
 3271    <joint
 3272      name="right_left_follower_base_joint"
 3273      type="fixed">
 3274      <origin
 3275        xyz="0.0125 -0.0495 0.105"
 3276        rpy="3.1416 -1.5708 -3.14" />
 3277      <parent
 3278        link="right_gripper_base" />
 3279      <child
 3280        link="right_left_follower_base" />
 3281      <axis
 3282        xyz="0 0 0" />
 3283    </joint>
 3284    <link
 3285      name="right_left_follower_link">
 3286      <inertial>
 3287        <origin
 3288          xyz="0.0156768196643142 -0.00956362585431919 0.0118525785611193"
 3289          rpy="0 0 0" />
 3290        <mass
 3291          value="0.0071141706519937" />
 3292        <inertia
 3293          ixx="6.69980474009144E-07"
 3294          ixy="6.04528286677352E-07"
 3295          ixz="1.44701689178541E-10"
 3296          iyy="1.29213312630168E-06"
 3297          iyz="-8.86511562830393E-11"
 3298          izz="1.40646689564264E-06" />
 3299      </inertial>
 3300      <visual>
 3301        <origin
 3302          xyz="0 0 0"
 3303          rpy="0 0 0" />
 3304        <geometry>
 3305          <mesh
 3306            filename="meshes/right_left_follower_link.STL" />
 3307        </geometry>
 3308        <material
 3309          name="">
 3310          <color
 3311            rgba="0.2078 0.2078 0.2078 1" />
 3312        </material>
 3313      </visual>
 3314      <collision>
 3315        <origin
 3316          xyz="0 0 0"
 3317          rpy="0 0 0" />
 3318        <geometry>
 3319          <mesh
 3320            filename="meshes/right_left_follower_link.STL" />
 3321        </geometry>
 3322      </collision>
 3323    </link>
 3324    <joint
 3325      name="right_left_follower_link_joint"
 3326      type="revolute">
 3327      <origin
 3328        xyz="0 0 0"
 3329        rpy="0 0 0" />
 3330      <parent
 3331        link="right_left_follower_base" />
 3332      <child
 3333        link="right_left_follower_link" />
 3334      <axis
 3335        xyz="0 0 1" />
 3336      <limit
 3337        lower="0"
 3338        upper="1.155"
 3339        effort="1"
 3340        velocity="2" />
 3341      <mimic
 3342          joint="right_gripper_joint"
 3343          multiplier="1"
 3344          offset="0" />
 3345    </joint>
 3346  
 3347    <link name="head_booster_stereo_rgb_link" />
 3348    <joint name="head_booster_stereo_rgb_joint" type="fixed">
 3349      <origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" />
 3350      <parent link="head_pitch_link" />
 3351      <child link="head_booster_stereo_rgb_link" />
 3352    </joint>
 3353  
 3354    <link name="waist_booster_stereo_rgb_link" />
 3355    <joint name="waist_booster_stereo_rgb_joint" type="fixed">
 3356      <origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" />
 3357      <parent link="trunk" />
 3358      <child link="waist_booster_stereo_rgb_link" />
 3359    </joint>
 3360  
 3361  </robot>
 3362  
 3363  
 3364  
 3365  
 3366  
 3367  
 3368  
 3369  
 3370  
 3371  
 3372  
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
| 1847 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1848 | name="left_gripper_base"&gt; | Configuration field | Sets name to "left_gripper_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1849 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1850 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1851 | xyz="-0.000214158460654316 0.000292195841677967 0.0609105681630206" | Configuration field | Sets xyz to "-0.000214158460654316 0.000292195841677967 0.0609105681630206". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1852 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1853 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1854 | value="0.211249914740315" /&gt; | Configuration field | Sets value to "0.211249914740315" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1855 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1856 | ixx="0.000212280073154038" | Configuration field | Sets ixx to "0.000212280073154038". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1857 | ixy="8.10414731017222E-09" | Configuration field | Sets ixy to "8.10414731017222E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1858 | ixz="-3.03276409122901E-07" | Configuration field | Sets ixz to "-3.03276409122901E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1859 | iyy="0.000158008587819615" | Configuration field | Sets iyy to "0.000158008587819615". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1860 | iyz="-8.05585795915661E-08" | Configuration field | Sets iyz to "-8.05585795915661E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1861 | izz="5.95883987132076E-05" /&gt; | Configuration field | Sets izz to "5.95883987132076E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1862 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1863 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1864 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1865 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1866 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1867 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1868 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1869 | filename="meshes/left_gripper_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_gripper_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1870 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1871 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1872 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1873 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1874 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1875 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1876 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1877 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1878 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1879 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1880 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1881 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1882 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1883 | filename="meshes/left_gripper_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_gripper_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1884 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1885 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1886 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1887 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1888 | name="left_gripper_base_joint" | Configuration field | Sets name to "left_gripper_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1889 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1890 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1891 | xyz="0 0.065 0" | Configuration field | Sets xyz to "0 0.065 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1892 | rpy="-1.5708 3.1416 0" /&gt; | Configuration field | Sets rpy to "-1.5708 3.1416 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1893 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1894 | link="left_wrist_roll_link" /&gt; | Configuration field | Sets link to "left_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1895 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1896 | link="left_gripper_base" /&gt; | Configuration field | Sets link to "left_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1897 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1898 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1899 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1900 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1901 | name="left_right_link_base"&gt; | Configuration field | Sets name to "left_right_link_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1902 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1903 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1904 | xyz="-1.38777878078145E-16 9.71445146547012E-17 0.0125" | Configuration field | Sets xyz to "-1.38777878078145E-16 9.71445146547012E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1905 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1906 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1907 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1908 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1909 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1910 | ixy="3.77362781412552E-27" | Configuration field | Sets ixy to "3.77362781412552E-27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1911 | ixz="1.11115498195504E-25" | Configuration field | Sets ixz to "1.11115498195504E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1912 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1913 | iyz="-5.25640148790293E-24" | Configuration field | Sets iyz to "-5.25640148790293E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1914 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1915 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1916 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1917 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1918 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1919 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1920 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1921 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1922 | filename="meshes/left_right_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1923 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1924 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1925 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1926 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1927 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1928 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1929 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1930 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1931 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1932 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1933 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1934 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1935 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1936 | filename="meshes/left_right_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1937 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1938 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1939 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1940 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1941 | name="left_right_link_base_joint" | Configuration field | Sets name to "left_right_link_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1942 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1943 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1944 | xyz="0.0125 0.0385 0.107" | Configuration field | Sets xyz to "0.0125 0.0385 0.107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1945 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1946 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 1947 | link="left_gripper_base" /&gt; | Configuration field | Sets link to "left_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1948 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 1949 | link="left_right_link_base" /&gt; | Configuration field | Sets link to "left_right_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1950 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 1951 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1952 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1953 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1954 | name="left_right_driving_link"&gt; | Configuration field | Sets name to "left_right_driving_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1955 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1956 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1957 | xyz="0.0161464761495926 0.00900457750366667 0.0121998215688557" | Configuration field | Sets xyz to "0.0161464761495926 0.00900457750366667 0.0121998215688557". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1958 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1959 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 1960 | value="0.0154358809141045" /&gt; | Configuration field | Sets value to "0.0154358809141045" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1961 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 1962 | ixx="9.16085006535857E-07" | Configuration field | Sets ixx to "9.16085006535857E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1963 | ixy="-7.18629432517257E-07" | Configuration field | Sets ixy to "-7.18629432517257E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1964 | ixz="-1.67339681174534E-13" | Configuration field | Sets ixz to "-1.67339681174534E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1965 | iyy="1.6550380435866E-06" | Configuration field | Sets iyy to "1.6550380435866E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1966 | iyz="-4.77204328884881E-13" | Configuration field | Sets iyz to "-4.77204328884881E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1967 | izz="1.70818172454445E-06" /&gt; | Configuration field | Sets izz to "1.70818172454445E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1968 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 1969 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1970 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1971 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1972 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1973 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1974 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1975 | filename="meshes/left_right_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1976 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1977 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1978 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1979 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 1980 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1981 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 1982 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 1983 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1984 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1985 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1986 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1987 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1988 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 1989 | filename="meshes/left_right_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1990 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 1991 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 1992 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 1993 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 1994 | name="left_gripper_joint" | Configuration field | Sets name to "left_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1995 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1996 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 1997 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1998 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1999 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2000 | link="left_right_link_base" /&gt; | Configuration field | Sets link to "left_right_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2001 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2002 | link="left_right_driving_link" /&gt; | Configuration field | Sets link to "left_right_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2003 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2004 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2005 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2006 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2007 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2008 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2009 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2010 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2011 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2012 | name="left_right_finger"&gt; | Configuration field | Sets name to "left_right_finger"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2013 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2014 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2015 | xyz="0.0212655118950936 0.000625334709415219 0.00899998120382246" | Configuration field | Sets xyz to "0.0212655118950936 0.000625334709415219 0.00899998120382246". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2016 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2017 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2018 | value="0.0184822323580201" /&gt; | Configuration field | Sets value to "0.0184822323580201" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2019 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2020 | ixx="6.68420231261452E-07" | Configuration field | Sets ixx to "6.68420231261452E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2021 | ixy="4.67248050856333E-07" | Configuration field | Sets ixy to "4.67248050856333E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2022 | ixz="-4.42907600340305E-12" | Configuration field | Sets ixz to "-4.42907600340305E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2023 | iyy="3.27351884923415E-06" | Configuration field | Sets iyy to "3.27351884923415E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2024 | iyz="1.68106979978565E-12" | Configuration field | Sets iyz to "1.68106979978565E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2025 | izz="3.15895357976903E-06" /&gt; | Configuration field | Sets izz to "3.15895357976903E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2026 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2027 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2028 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2029 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2030 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2031 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2032 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2033 | filename="meshes/left_right_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2034 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2035 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2036 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2037 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2038 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2039 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2040 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2041 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2042 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2043 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2044 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2045 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2046 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2047 | filename="meshes/left_right_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2048 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2049 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2050 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2051 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2052 | name="left_right_finger_joint" | Configuration field | Sets name to "left_right_finger_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2053 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2054 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2055 | xyz="0.035855 0.021873 0.0035" | Configuration field | Sets xyz to "0.035855 0.021873 0.0035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2056 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2057 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2058 | link="left_right_driving_link" /&gt; | Configuration field | Sets link to "left_right_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2059 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2060 | link="left_right_finger" /&gt; | Configuration field | Sets link to "left_right_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2061 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2062 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2063 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2064 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2065 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2066 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2067 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2068 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2069 | joint="left_gripper_joint" | Configuration field | Sets joint to "left_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2070 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2071 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2072 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2073 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2074 | name="left_right_finger_force_sensor"&gt; | Configuration field | Sets name to "left_right_finger_force_sensor"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2075 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2076 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2077 | xyz="-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515" | Configuration field | Sets xyz to "-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2078 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2079 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2080 | value="0.00521346466188327" /&gt; | Configuration field | Sets value to "0.00521346466188327" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2081 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2082 | ixx="2.07500481816345E-07" | Configuration field | Sets ixx to "2.07500481816345E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2083 | ixy="1.15220021810815E-10" | Configuration field | Sets ixy to "1.15220021810815E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2084 | ixz="-1.41599328099847E-09" | Configuration field | Sets ixz to "-1.41599328099847E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2085 | iyy="8.20750081489858E-07" | Configuration field | Sets iyy to "8.20750081489858E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2086 | iyz="3.76746588865964E-11" | Configuration field | Sets iyz to "3.76746588865964E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2087 | izz="1.01234830330278E-06" /&gt; | Configuration field | Sets izz to "1.01234830330278E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2088 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2089 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2090 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2091 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2092 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2093 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2094 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2095 | filename="meshes/left_right_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2096 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2097 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2098 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2099 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2100 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2101 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2102 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2103 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2104 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2105 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2106 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2107 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2108 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2109 | filename="meshes/left_right_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2110 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2111 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2112 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2113 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2114 | name="left_right_finger_force_sensor_joint" | Configuration field | Sets name to "left_right_finger_force_sensor_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2115 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2116 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2117 | xyz="0.024225 -0.0145 0.009" | Configuration field | Sets xyz to "0.024225 -0.0145 0.009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2118 | rpy="-1.5708 0 0" /&gt; | Configuration field | Sets rpy to "-1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2119 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2120 | link="left_right_finger" /&gt; | Configuration field | Sets link to "left_right_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2121 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2122 | link="left_right_finger_force_sensor" /&gt; | Configuration field | Sets link to "left_right_finger_force_sensor" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2123 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2124 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2125 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2126 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2127 | name="left_left_link_base"&gt; | Configuration field | Sets name to "left_left_link_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2128 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2129 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2130 | xyz="-1.2490009027033E-16 9.0205620750794E-17 0.0125" | Configuration field | Sets xyz to "-1.2490009027033E-16 9.0205620750794E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2131 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2132 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2133 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2134 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2135 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2136 | ixy="-1.07586221676685E-26" | Configuration field | Sets ixy to "-1.07586221676685E-26". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2137 | ixz="-1.57099934680936E-25" | Configuration field | Sets ixz to "-1.57099934680936E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2138 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2139 | iyz="-4.21829680382917E-24" | Configuration field | Sets iyz to "-4.21829680382917E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2140 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2141 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2142 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2143 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2144 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2145 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2146 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2147 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2148 | filename="meshes/left_left_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2149 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2150 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2151 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2152 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2153 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2154 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2155 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2156 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2157 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2158 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2159 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2160 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2161 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2162 | filename="meshes/left_left_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2163 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2164 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2165 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2166 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2167 | name="left_left_link_base_joint" | Configuration field | Sets name to "left_left_link_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2168 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2169 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2170 | xyz="0.0125 -0.0385 0.107" | Configuration field | Sets xyz to "0.0125 -0.0385 0.107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2171 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2172 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2173 | link="left_gripper_base" /&gt; | Configuration field | Sets link to "left_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2174 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2175 | link="left_left_link_base" /&gt; | Configuration field | Sets link to "left_left_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2176 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2177 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2178 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2179 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2180 | name="left_left_driving_link"&gt; | Configuration field | Sets name to "left_left_driving_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2181 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2182 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2183 | xyz="0.0153030336563716 -0.00845384759330391 0.012300993751247" | Configuration field | Sets xyz to "0.0153030336563716 -0.00845384759330391 0.012300993751247". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2184 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2185 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2186 | value="0.0148023924454544" /&gt; | Configuration field | Sets value to "0.0148023924454544" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2187 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2188 | ixx="9.04762302366458E-07" | Configuration field | Sets ixx to "9.04762302366458E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2189 | ixy="7.18629432517259E-07" | Configuration field | Sets ixy to "7.18629432517259E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2190 | ixz="1.67339680831649E-13" | Configuration field | Sets ixz to "1.67339680831649E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2191 | iyy="1.64371533941719E-06" | Configuration field | Sets iyy to "1.64371533941719E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2192 | iyz="-4.77204328513854E-13" | Configuration field | Sets iyz to "-4.77204328513854E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2193 | izz="1.70695896791798E-06" /&gt; | Configuration field | Sets izz to "1.70695896791798E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2194 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2195 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2196 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2197 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2198 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2199 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2200 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2201 | filename="meshes/left_left_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2202 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2203 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2204 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2205 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2206 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2207 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2208 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2209 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2210 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2211 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2212 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2213 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2214 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2215 | filename="meshes/left_left_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2216 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2217 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2218 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2219 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2220 | name="left_left_driving_link_joint" | Configuration field | Sets name to "left_left_driving_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2221 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2222 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2223 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2224 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2225 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2226 | link="left_left_link_base" /&gt; | Configuration field | Sets link to "left_left_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2227 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2228 | link="left_left_driving_link" /&gt; | Configuration field | Sets link to "left_left_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2229 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2230 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2231 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2232 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2233 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2234 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2235 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2236 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2237 | joint="left_gripper_joint" | Configuration field | Sets joint to "left_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2238 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2239 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2240 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2241 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2242 | name="left_left_finger"&gt; | Configuration field | Sets name to "left_left_finger"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2243 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2244 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2245 | xyz="0.0212655075308553 -0.000625333544549231 0.00900001879617756" | Configuration field | Sets xyz to "0.0212655075308553 -0.000625333544549231 0.00900001879617756". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2246 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2247 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2248 | value="0.0184822323580201" /&gt; | Configuration field | Sets value to "0.0184822323580201" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2249 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2250 | ixx="6.68420231261457E-07" | Configuration field | Sets ixx to "6.68420231261457E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2251 | ixy="-4.67248050856344E-07" | Configuration field | Sets ixy to "-4.67248050856344E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2252 | ixz="4.42907600362128E-12" | Configuration field | Sets ixz to "4.42907600362128E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2253 | iyy="3.27351884923415E-06" | Configuration field | Sets iyy to "3.27351884923415E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2254 | iyz="1.68106979977701E-12" | Configuration field | Sets iyz to "1.68106979977701E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2255 | izz="3.15895357976903E-06" /&gt; | Configuration field | Sets izz to "3.15895357976903E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2256 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2257 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2258 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2259 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2260 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2261 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2262 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2263 | filename="meshes/left_left_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2264 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2265 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2266 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2267 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2268 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2269 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2270 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2271 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2272 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2273 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2274 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2275 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2276 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2277 | filename="meshes/left_left_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2278 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2279 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2280 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2281 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2282 | name="left_left_finger_joint" | Configuration field | Sets name to "left_left_finger_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2283 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2284 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2285 | xyz="0.035855 -0.021873 0.0035" | Configuration field | Sets xyz to "0.035855 -0.021873 0.0035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2286 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2287 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2288 | link="left_left_driving_link" /&gt; | Configuration field | Sets link to "left_left_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2289 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2290 | link="left_left_finger" /&gt; | Configuration field | Sets link to "left_left_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2291 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2292 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2293 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2294 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2295 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2296 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2297 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2298 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2299 | joint="left_left_driving_link_joint" | Configuration field | Sets joint to "left_left_driving_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2300 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2301 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2302 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2303 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2304 | name="left_left_finger_force_sensor"&gt; | Configuration field | Sets name to "left_left_finger_force_sensor"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2305 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2306 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2307 | xyz="-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947" | Configuration field | Sets xyz to "-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2308 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2309 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2310 | value="0.00521346466188326" /&gt; | Configuration field | Sets value to "0.00521346466188326" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2311 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2312 | ixx="2.07500481816345E-07" | Configuration field | Sets ixx to "2.07500481816345E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2313 | ixy="1.1522002181286E-10" | Configuration field | Sets ixy to "1.1522002181286E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2314 | ixz="-1.41599328099777E-09" | Configuration field | Sets ixz to "-1.41599328099777E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2315 | iyy="8.20750081489856E-07" | Configuration field | Sets iyy to "8.20750081489856E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2316 | iyz="3.76746588865185E-11" | Configuration field | Sets iyz to "3.76746588865185E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2317 | izz="1.01234830330278E-06" /&gt; | Configuration field | Sets izz to "1.01234830330278E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2318 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2319 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2320 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2321 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2322 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2323 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2324 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2325 | filename="meshes/left_left_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2326 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2327 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2328 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2329 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2330 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2331 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2332 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2333 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2334 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2335 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2336 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2337 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2338 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2339 | filename="meshes/left_left_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2340 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2341 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2342 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2343 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2344 | name="left_left_finger_force_sensor_joint" | Configuration field | Sets name to "left_left_finger_force_sensor_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2345 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2346 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2347 | xyz="0.024225 0.0145 0.009" | Configuration field | Sets xyz to "0.024225 0.0145 0.009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2348 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2349 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2350 | link="left_left_finger" /&gt; | Configuration field | Sets link to "left_left_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2351 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2352 | link="left_left_finger_force_sensor" /&gt; | Configuration field | Sets link to "left_left_finger_force_sensor" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2353 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2354 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2355 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2357 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2358 | name="left_right_follower_base"&gt; | Configuration field | Sets name to "left_right_follower_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2359 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2360 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2361 | xyz="-1.38777878078145E-16 8.32667268468867E-17 0.0125" | Configuration field | Sets xyz to "-1.38777878078145E-16 8.32667268468867E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2362 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2363 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2364 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2365 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2366 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2367 | ixy="-8.42049410957122E-27" | Configuration field | Sets ixy to "-8.42049410957122E-27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2368 | ixz="-4.41612817112238E-24" | Configuration field | Sets ixz to "-4.41612817112238E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2369 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2370 | iyz="6.21965430846363E-24" | Configuration field | Sets iyz to "6.21965430846363E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2371 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2372 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2373 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2374 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2375 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2376 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2377 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2378 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2379 | filename="meshes/left_right_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2380 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2381 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2382 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2383 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2384 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2385 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2386 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2387 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2388 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2389 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2390 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2391 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2392 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2393 | filename="meshes/left_right_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2394 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2395 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2396 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2397 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2398 | name="left_right_follower_base_joint" | Configuration field | Sets name to "left_right_follower_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2399 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2400 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2401 | xyz="0.0125 0.0495 0.105" | Configuration field | Sets xyz to "0.0125 0.0495 0.105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2402 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2403 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2404 | link="left_gripper_base" /&gt; | Configuration field | Sets link to "left_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2405 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2406 | link="left_right_follower_base" /&gt; | Configuration field | Sets link to "left_right_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2407 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2408 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2409 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2410 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2411 | name="left_right_follower_link"&gt; | Configuration field | Sets name to "left_right_follower_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2412 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2413 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2414 | xyz="0.0156768196643144 0.00956362585432053 0.0118639367972275" | Configuration field | Sets xyz to "0.0156768196643144 0.00956362585432053 0.0118639367972275". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2415 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2416 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2417 | value="0.00711417065199371" /&gt; | Configuration field | Sets value to "0.00711417065199371" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2418 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2419 | ixx="6.6998047400914E-07" | Configuration field | Sets ixx to "6.6998047400914E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2420 | ixy="-6.0452828667735E-07" | Configuration field | Sets ixy to "-6.0452828667735E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2421 | ixz="-1.44701689181414E-10" | Configuration field | Sets ixz to "-1.44701689181414E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2422 | iyy="1.29213312630169E-06" | Configuration field | Sets iyy to "1.29213312630169E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2423 | iyz="-8.86511562843755E-11" | Configuration field | Sets iyz to "-8.86511562843755E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2424 | izz="1.40646689564264E-06" /&gt; | Configuration field | Sets izz to "1.40646689564264E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2425 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2426 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2427 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2428 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2429 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2430 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2431 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2432 | filename="meshes/left_right_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2433 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2434 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2435 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2436 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2437 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2438 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2439 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2440 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2441 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2442 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2443 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2444 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2445 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2446 | filename="meshes/left_right_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_right_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2447 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2448 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2449 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2450 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2451 | name="left_right_follower_link_joint" | Configuration field | Sets name to "left_right_follower_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2452 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2453 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2454 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2455 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2456 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2457 | link="left_right_follower_base" /&gt; | Configuration field | Sets link to "left_right_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2458 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2459 | link="left_right_follower_link" /&gt; | Configuration field | Sets link to "left_right_follower_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2460 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2461 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2462 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2463 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2464 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2465 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2466 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2467 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2468 | joint="left_gripper_joint" | Configuration field | Sets joint to "left_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2469 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2470 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2471 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2472 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2473 | name="left_left_follower_base"&gt; | Configuration field | Sets name to "left_left_follower_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2474 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2475 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2476 | xyz="-1.11022302462516E-16 9.71445146547012E-17 0.0125" | Configuration field | Sets xyz to "-1.11022302462516E-16 9.71445146547012E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2477 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2478 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2479 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2480 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2481 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2482 | ixy="-5.43271265229899E-26" | Configuration field | Sets ixy to "-5.43271265229899E-26". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2483 | ixz="4.56135752872843E-24" | Configuration field | Sets ixz to "4.56135752872843E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2484 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2485 | iyz="1.28521046604231E-25" | Configuration field | Sets iyz to "1.28521046604231E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2486 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2487 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2488 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2489 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2490 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2491 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2492 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2493 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2494 | filename="meshes/left_left_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2495 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2496 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2497 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2498 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2499 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2500 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2501 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2502 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2503 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2504 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2505 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2506 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2507 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2508 | filename="meshes/left_left_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2509 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2510 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2511 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2512 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2513 | name="left_left_follower_base_joint" | Configuration field | Sets name to "left_left_follower_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2514 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2515 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2516 | xyz="0.0125 -0.0495 0.105" | Configuration field | Sets xyz to "0.0125 -0.0495 0.105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2517 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2518 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2519 | link="left_gripper_base" /&gt; | Configuration field | Sets link to "left_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2520 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2521 | link="left_left_follower_base" /&gt; | Configuration field | Sets link to "left_left_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2522 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2523 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2524 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2525 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2526 | name="left_left_follower_link"&gt; | Configuration field | Sets name to "left_left_follower_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2527 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2528 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2529 | xyz="0.0156768196643142 -0.00956362585431919 0.0118525785611193" | Configuration field | Sets xyz to "0.0156768196643142 -0.00956362585431919 0.0118525785611193". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2530 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2531 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2532 | value="0.0071141706519937" /&gt; | Configuration field | Sets value to "0.0071141706519937" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2533 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2534 | ixx="6.69980474009144E-07" | Configuration field | Sets ixx to "6.69980474009144E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2535 | ixy="6.04528286677352E-07" | Configuration field | Sets ixy to "6.04528286677352E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2536 | ixz="1.44701689178541E-10" | Configuration field | Sets ixz to "1.44701689178541E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2537 | iyy="1.29213312630168E-06" | Configuration field | Sets iyy to "1.29213312630168E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2538 | iyz="-8.86511562830393E-11" | Configuration field | Sets iyz to "-8.86511562830393E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2539 | izz="1.40646689564264E-06" /&gt; | Configuration field | Sets izz to "1.40646689564264E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2540 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2541 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2542 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2543 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2544 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2545 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2546 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2547 | filename="meshes/left_left_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2548 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2549 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2550 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2551 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2552 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2553 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2554 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2555 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2556 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2557 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2558 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2559 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2560 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2561 | filename="meshes/left_left_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/left_left_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2562 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2563 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2564 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2565 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2566 | name="left_left_follower_link_joint" | Configuration field | Sets name to "left_left_follower_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2567 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2568 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2569 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2570 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2571 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2572 | link="left_left_follower_base" /&gt; | Configuration field | Sets link to "left_left_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2573 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2574 | link="left_left_follower_link" /&gt; | Configuration field | Sets link to "left_left_follower_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2575 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2576 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2577 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2578 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2579 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2580 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2581 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2582 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2583 | joint="left_gripper_joint" | Configuration field | Sets joint to "left_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2584 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2585 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2586 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2587 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2588 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2589 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2590 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2592 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2593 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2594 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2595 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2596 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2597 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2599 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2600 | name="right_gripper_base"&gt; | Configuration field | Sets name to "right_gripper_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2601 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2602 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2603 | xyz="-0.000214158460654316 0.000292195841677967 0.0609105681630206" | Configuration field | Sets xyz to "-0.000214158460654316 0.000292195841677967 0.0609105681630206". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2604 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2605 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2606 | value="0.211249914740315" /&gt; | Configuration field | Sets value to "0.211249914740315" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2607 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2608 | ixx="0.000212280073154038" | Configuration field | Sets ixx to "0.000212280073154038". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2609 | ixy="8.10414731017222E-09" | Configuration field | Sets ixy to "8.10414731017222E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2610 | ixz="-3.03276409122901E-07" | Configuration field | Sets ixz to "-3.03276409122901E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2611 | iyy="0.000158008587819615" | Configuration field | Sets iyy to "0.000158008587819615". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2612 | iyz="-8.05585795915661E-08" | Configuration field | Sets iyz to "-8.05585795915661E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2613 | izz="5.95883987132076E-05" /&gt; | Configuration field | Sets izz to "5.95883987132076E-05" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2614 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2615 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2616 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2617 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2618 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2619 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2620 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2621 | filename="meshes/right_gripper_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_gripper_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2622 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2623 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2624 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2625 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2626 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2627 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2628 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2629 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2630 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2631 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2632 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2633 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2634 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2635 | filename="meshes/right_gripper_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_gripper_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2636 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2637 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2638 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2639 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2640 | name="right_gripper_base_joint" | Configuration field | Sets name to "right_gripper_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2641 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2642 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2643 | xyz="0 -0.065 0" | Configuration field | Sets xyz to "0 -0.065 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2644 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2645 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2646 | link="right_wrist_roll_link" /&gt; | Configuration field | Sets link to "right_wrist_roll_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2647 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2648 | link="right_gripper_base" /&gt; | Configuration field | Sets link to "right_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2649 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2650 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2651 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2652 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2653 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2654 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2656 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2657 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2658 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2659 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2660 | name="right_right_link_base"&gt; | Configuration field | Sets name to "right_right_link_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2661 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2662 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2663 | xyz="-1.38777878078145E-16 9.71445146547012E-17 0.0125" | Configuration field | Sets xyz to "-1.38777878078145E-16 9.71445146547012E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2664 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2665 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2666 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2667 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2668 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2669 | ixy="3.77362781412552E-27" | Configuration field | Sets ixy to "3.77362781412552E-27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2670 | ixz="1.11115498195504E-25" | Configuration field | Sets ixz to "1.11115498195504E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2671 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2672 | iyz="-5.25640148790293E-24" | Configuration field | Sets iyz to "-5.25640148790293E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2673 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2674 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2675 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2676 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2677 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2678 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2679 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2680 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2681 | filename="meshes/right_right_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2682 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2683 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2684 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2685 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2686 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2687 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2688 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2689 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2690 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2691 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2692 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2693 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2694 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2695 | filename="meshes/right_right_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2696 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2697 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2698 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2699 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2700 | name="right_right_link_base_joint" | Configuration field | Sets name to "right_right_link_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2701 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2702 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2703 | xyz="0.0125 0.0385 0.107" | Configuration field | Sets xyz to "0.0125 0.0385 0.107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2704 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2705 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2706 | link="right_gripper_base" /&gt; | Configuration field | Sets link to "right_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2707 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2708 | link="right_right_link_base" /&gt; | Configuration field | Sets link to "right_right_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2709 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2710 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2711 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2712 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2713 | name="right_right_driving_link"&gt; | Configuration field | Sets name to "right_right_driving_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2714 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2715 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2716 | xyz="0.0161464761495926 0.00900457750366667 0.0121998215688557" | Configuration field | Sets xyz to "0.0161464761495926 0.00900457750366667 0.0121998215688557". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2717 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2718 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2719 | value="0.0154358809141045" /&gt; | Configuration field | Sets value to "0.0154358809141045" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2720 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2721 | ixx="9.16085006535857E-07" | Configuration field | Sets ixx to "9.16085006535857E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2722 | ixy="-7.18629432517257E-07" | Configuration field | Sets ixy to "-7.18629432517257E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2723 | ixz="-1.67339681174534E-13" | Configuration field | Sets ixz to "-1.67339681174534E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2724 | iyy="1.6550380435866E-06" | Configuration field | Sets iyy to "1.6550380435866E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2725 | iyz="-4.77204328884881E-13" | Configuration field | Sets iyz to "-4.77204328884881E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2726 | izz="1.70818172454445E-06" /&gt; | Configuration field | Sets izz to "1.70818172454445E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2727 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2728 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2729 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2730 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2731 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2732 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2733 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2734 | filename="meshes/right_right_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2735 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2736 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2737 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2738 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2739 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2740 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2741 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2742 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2743 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2744 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2745 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2746 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2747 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2748 | filename="meshes/right_right_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2749 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2750 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2751 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2752 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2753 | name="right_gripper_joint" | Configuration field | Sets name to "right_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2754 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2755 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2756 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2757 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2758 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2759 | link="right_right_link_base" /&gt; | Configuration field | Sets link to "right_right_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2760 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2761 | link="right_right_driving_link" /&gt; | Configuration field | Sets link to "right_right_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2762 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2763 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2764 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2765 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2766 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2767 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2768 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2769 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2770 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2771 | name="right_right_finger"&gt; | Configuration field | Sets name to "right_right_finger"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2772 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2773 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2774 | xyz="0.0212655118950936 0.000625334709415219 0.00899998120382246" | Configuration field | Sets xyz to "0.0212655118950936 0.000625334709415219 0.00899998120382246". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2775 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2776 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2777 | value="0.0184822323580201" /&gt; | Configuration field | Sets value to "0.0184822323580201" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2778 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2779 | ixx="6.68420231261452E-07" | Configuration field | Sets ixx to "6.68420231261452E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2780 | ixy="4.67248050856333E-07" | Configuration field | Sets ixy to "4.67248050856333E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2781 | ixz="-4.42907600340305E-12" | Configuration field | Sets ixz to "-4.42907600340305E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2782 | iyy="3.27351884923415E-06" | Configuration field | Sets iyy to "3.27351884923415E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2783 | iyz="1.68106979978565E-12" | Configuration field | Sets iyz to "1.68106979978565E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2784 | izz="3.15895357976903E-06" /&gt; | Configuration field | Sets izz to "3.15895357976903E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2785 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2786 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2787 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2788 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2789 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2790 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2791 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2792 | filename="meshes/right_right_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2793 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2794 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2795 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2796 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2797 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2798 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2799 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2800 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2801 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2802 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2803 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2804 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2805 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2806 | filename="meshes/right_right_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2807 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2808 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2809 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2810 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2811 | name="right_right_finger_joint" | Configuration field | Sets name to "right_right_finger_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2812 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2813 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2814 | xyz="0.035855 0.021873 0.0035" | Configuration field | Sets xyz to "0.035855 0.021873 0.0035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2815 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2816 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2817 | link="right_right_driving_link" /&gt; | Configuration field | Sets link to "right_right_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2818 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2819 | link="right_right_finger" /&gt; | Configuration field | Sets link to "right_right_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2820 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2821 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2822 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2823 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2824 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2825 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2826 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2827 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2828 | joint="right_gripper_joint" | Configuration field | Sets joint to "right_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2829 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2830 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2831 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2832 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2833 | name="right_right_finger_force_sensor"&gt; | Configuration field | Sets name to "right_right_finger_force_sensor"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2834 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2835 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2836 | xyz="-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515" | Configuration field | Sets xyz to "-0.000163132103828484 -2.9106637207869E-05 0.00475283838179515". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2837 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2838 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2839 | value="0.00521346466188327" /&gt; | Configuration field | Sets value to "0.00521346466188327" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2840 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2841 | ixx="2.07500481816345E-07" | Configuration field | Sets ixx to "2.07500481816345E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2842 | ixy="1.15220021810815E-10" | Configuration field | Sets ixy to "1.15220021810815E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2843 | ixz="-1.41599328099847E-09" | Configuration field | Sets ixz to "-1.41599328099847E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2844 | iyy="8.20750081489858E-07" | Configuration field | Sets iyy to "8.20750081489858E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2845 | iyz="3.76746588865964E-11" | Configuration field | Sets iyz to "3.76746588865964E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2846 | izz="1.01234830330278E-06" /&gt; | Configuration field | Sets izz to "1.01234830330278E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2847 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2848 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2849 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2850 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2851 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2852 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2853 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2854 | filename="meshes/right_right_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2855 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2856 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2857 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2858 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2859 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2860 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2861 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2862 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2863 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2864 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2865 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2866 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2867 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2868 | filename="meshes/right_right_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2869 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2870 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2871 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2872 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2873 | name="right_right_finger_force_sensor_joint" | Configuration field | Sets name to "right_right_finger_force_sensor_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2874 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2875 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2876 | xyz="0.024225 -0.0145 0.009" | Configuration field | Sets xyz to "0.024225 -0.0145 0.009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2877 | rpy="-1.5708 0 0" /&gt; | Configuration field | Sets rpy to "-1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2878 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2879 | link="right_right_finger" /&gt; | Configuration field | Sets link to "right_right_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2880 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2881 | link="right_right_finger_force_sensor" /&gt; | Configuration field | Sets link to "right_right_finger_force_sensor" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2882 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2883 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2884 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2885 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2886 | name="right_left_link_base"&gt; | Configuration field | Sets name to "right_left_link_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2887 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2888 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2889 | xyz="-1.2490009027033E-16 9.0205620750794E-17 0.0125" | Configuration field | Sets xyz to "-1.2490009027033E-16 9.0205620750794E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2890 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2891 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2892 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2893 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2894 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2895 | ixy="-1.07586221676685E-26" | Configuration field | Sets ixy to "-1.07586221676685E-26". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2896 | ixz="-1.57099934680936E-25" | Configuration field | Sets ixz to "-1.57099934680936E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2897 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2898 | iyz="-4.21829680382917E-24" | Configuration field | Sets iyz to "-4.21829680382917E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2899 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2900 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2901 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2902 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2903 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2904 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2905 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2906 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2907 | filename="meshes/right_left_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2908 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2909 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2910 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2911 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2912 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2913 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2914 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2915 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2916 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2917 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2918 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2919 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2920 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2921 | filename="meshes/right_left_link_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_link_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2922 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2923 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2924 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2925 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2926 | name="right_left_link_base_joint" | Configuration field | Sets name to "right_left_link_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2927 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2928 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2929 | xyz="0.0125 -0.0385 0.107" | Configuration field | Sets xyz to "0.0125 -0.0385 0.107". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2930 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2931 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2932 | link="right_gripper_base" /&gt; | Configuration field | Sets link to "right_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2933 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2934 | link="right_left_link_base" /&gt; | Configuration field | Sets link to "right_left_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2935 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2936 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2937 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2938 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2939 | name="right_left_driving_link"&gt; | Configuration field | Sets name to "right_left_driving_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2940 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2941 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2942 | xyz="0.0153030336563716 -0.00845384759330391 0.012300993751247" | Configuration field | Sets xyz to "0.0153030336563716 -0.00845384759330391 0.012300993751247". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2943 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2944 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 2945 | value="0.0148023924454544" /&gt; | Configuration field | Sets value to "0.0148023924454544" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2946 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 2947 | ixx="9.04762302366458E-07" | Configuration field | Sets ixx to "9.04762302366458E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2948 | ixy="7.18629432517259E-07" | Configuration field | Sets ixy to "7.18629432517259E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2949 | ixz="1.67339680831649E-13" | Configuration field | Sets ixz to "1.67339680831649E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2950 | iyy="1.64371533941719E-06" | Configuration field | Sets iyy to "1.64371533941719E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2951 | iyz="-4.77204328513854E-13" | Configuration field | Sets iyz to "-4.77204328513854E-13". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2952 | izz="1.70695896791798E-06" /&gt; | Configuration field | Sets izz to "1.70695896791798E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2953 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 2954 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2955 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2956 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2957 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2958 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2959 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2960 | filename="meshes/right_left_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2961 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2962 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2963 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2964 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 2965 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2966 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 2967 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 2968 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2969 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2970 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2971 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2972 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2973 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 2974 | filename="meshes/right_left_driving_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_driving_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2975 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 2976 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 2977 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 2978 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 2979 | name="right_left_driving_link_joint" | Configuration field | Sets name to "right_left_driving_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2980 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2981 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 2982 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2983 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2984 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 2985 | link="right_left_link_base" /&gt; | Configuration field | Sets link to "right_left_link_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2986 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 2987 | link="right_left_driving_link" /&gt; | Configuration field | Sets link to "right_left_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2988 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 2989 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2990 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 2991 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2992 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2993 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2994 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2995 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 2996 | joint="right_gripper_joint" | Configuration field | Sets joint to "right_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2997 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2998 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2999 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3000 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3001 | name="right_left_finger"&gt; | Configuration field | Sets name to "right_left_finger"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3002 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3003 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3004 | xyz="0.0212655075308553 -0.000625333544549231 0.00900001879617756" | Configuration field | Sets xyz to "0.0212655075308553 -0.000625333544549231 0.00900001879617756". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3005 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3006 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3007 | value="0.0184822323580201" /&gt; | Configuration field | Sets value to "0.0184822323580201" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3008 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3009 | ixx="6.68420231261457E-07" | Configuration field | Sets ixx to "6.68420231261457E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3010 | ixy="-4.67248050856344E-07" | Configuration field | Sets ixy to "-4.67248050856344E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3011 | ixz="4.42907600362128E-12" | Configuration field | Sets ixz to "4.42907600362128E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3012 | iyy="3.27351884923415E-06" | Configuration field | Sets iyy to "3.27351884923415E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3013 | iyz="1.68106979977701E-12" | Configuration field | Sets iyz to "1.68106979977701E-12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3014 | izz="3.15895357976903E-06" /&gt; | Configuration field | Sets izz to "3.15895357976903E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3015 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3016 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3017 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3018 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3019 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3020 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3021 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3022 | filename="meshes/right_left_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3023 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3024 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3025 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3026 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3027 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3028 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3029 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3030 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3031 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3032 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3033 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3034 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3035 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3036 | filename="meshes/right_left_finger.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_finger.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3037 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3038 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3039 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3040 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3041 | name="right_left_finger_joint" | Configuration field | Sets name to "right_left_finger_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3042 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3043 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3044 | xyz="0.035855 -0.021873 0.0035" | Configuration field | Sets xyz to "0.035855 -0.021873 0.0035". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3045 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3046 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3047 | link="right_left_driving_link" /&gt; | Configuration field | Sets link to "right_left_driving_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3048 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3049 | link="right_left_finger" /&gt; | Configuration field | Sets link to "right_left_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3050 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3051 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3052 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3053 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3054 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3055 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3056 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3057 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 3058 | joint="right_left_driving_link_joint" | Configuration field | Sets joint to "right_left_driving_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3059 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3060 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3061 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3062 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3063 | name="right_left_finger_force_sensor"&gt; | Configuration field | Sets name to "right_left_finger_force_sensor"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3064 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3065 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3066 | xyz="-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947" | Configuration field | Sets xyz to "-0.000163132103828428 -2.91066372078014E-05 0.0047528383817947". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3067 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3068 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3069 | value="0.00521346466188326" /&gt; | Configuration field | Sets value to "0.00521346466188326" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3070 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3071 | ixx="2.07500481816345E-07" | Configuration field | Sets ixx to "2.07500481816345E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3072 | ixy="1.1522002181286E-10" | Configuration field | Sets ixy to "1.1522002181286E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3073 | ixz="-1.41599328099777E-09" | Configuration field | Sets ixz to "-1.41599328099777E-09". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3074 | iyy="8.20750081489856E-07" | Configuration field | Sets iyy to "8.20750081489856E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3075 | iyz="3.76746588865185E-11" | Configuration field | Sets iyz to "3.76746588865185E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3076 | izz="1.01234830330278E-06" /&gt; | Configuration field | Sets izz to "1.01234830330278E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3077 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3078 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3079 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3080 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3081 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3082 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3083 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3084 | filename="meshes/right_left_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3085 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3086 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3087 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3088 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3089 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3090 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3091 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3092 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3093 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3094 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3095 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3096 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3097 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3098 | filename="meshes/right_left_finger_force_sensor.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_finger_force_sensor.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3099 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3100 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3101 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3102 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3103 | name="right_left_finger_force_sensor_joint" | Configuration field | Sets name to "right_left_finger_force_sensor_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3104 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3105 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3106 | xyz="0.024225 0.0145 0.009" | Configuration field | Sets xyz to "0.024225 0.0145 0.009". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3107 | rpy="1.5708 0 0" /&gt; | Configuration field | Sets rpy to "1.5708 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3108 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3109 | link="right_left_finger" /&gt; | Configuration field | Sets link to "right_left_finger" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3110 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3111 | link="right_left_finger_force_sensor" /&gt; | Configuration field | Sets link to "right_left_finger_force_sensor" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3112 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3113 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3114 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3116 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3117 | name="right_right_follower_base"&gt; | Configuration field | Sets name to "right_right_follower_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3118 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3119 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3120 | xyz="-1.38777878078145E-16 8.32667268468867E-17 0.0125" | Configuration field | Sets xyz to "-1.38777878078145E-16 8.32667268468867E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3121 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3122 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3123 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3124 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3125 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3126 | ixy="-8.42049410957122E-27" | Configuration field | Sets ixy to "-8.42049410957122E-27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3127 | ixz="-4.41612817112238E-24" | Configuration field | Sets ixz to "-4.41612817112238E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3128 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3129 | iyz="6.21965430846363E-24" | Configuration field | Sets iyz to "6.21965430846363E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3130 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3131 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3132 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3133 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3134 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3135 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3136 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3137 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3138 | filename="meshes/right_right_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3139 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3140 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3141 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3142 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3143 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3144 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3145 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3146 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3147 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3148 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3149 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3150 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3151 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3152 | filename="meshes/right_right_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3153 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3154 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3155 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3156 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3157 | name="right_right_follower_base_joint" | Configuration field | Sets name to "right_right_follower_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3158 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3159 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3160 | xyz="0.0125 0.0495 0.105" | Configuration field | Sets xyz to "0.0125 0.0495 0.105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3161 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3162 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3163 | link="right_gripper_base" /&gt; | Configuration field | Sets link to "right_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3164 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3165 | link="right_right_follower_base" /&gt; | Configuration field | Sets link to "right_right_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3166 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3167 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3168 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3169 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3170 | name="right_right_follower_link"&gt; | Configuration field | Sets name to "right_right_follower_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3171 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3172 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3173 | xyz="0.0156768196643144 0.00956362585432053 0.0118639367972275" | Configuration field | Sets xyz to "0.0156768196643144 0.00956362585432053 0.0118639367972275". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3174 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3175 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3176 | value="0.00711417065199371" /&gt; | Configuration field | Sets value to "0.00711417065199371" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3177 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3178 | ixx="6.6998047400914E-07" | Configuration field | Sets ixx to "6.6998047400914E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3179 | ixy="-6.0452828667735E-07" | Configuration field | Sets ixy to "-6.0452828667735E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3180 | ixz="-1.44701689181414E-10" | Configuration field | Sets ixz to "-1.44701689181414E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3181 | iyy="1.29213312630169E-06" | Configuration field | Sets iyy to "1.29213312630169E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3182 | iyz="-8.86511562843755E-11" | Configuration field | Sets iyz to "-8.86511562843755E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3183 | izz="1.40646689564264E-06" /&gt; | Configuration field | Sets izz to "1.40646689564264E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3184 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3185 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3186 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3187 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3188 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3189 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3190 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3191 | filename="meshes/right_right_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3192 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3193 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3194 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3195 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3196 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3197 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3198 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3199 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3200 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3201 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3202 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3203 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3204 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3205 | filename="meshes/right_right_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_right_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3206 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3207 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3208 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3209 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3210 | name="right_right_follower_link_joint" | Configuration field | Sets name to "right_right_follower_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3211 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3212 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3213 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3214 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3215 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3216 | link="right_right_follower_base" /&gt; | Configuration field | Sets link to "right_right_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3217 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3218 | link="right_right_follower_link" /&gt; | Configuration field | Sets link to "right_right_follower_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3219 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3220 | xyz="0 0 -1" /&gt; | Configuration field | Sets xyz to "0 0 -1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3221 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3222 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3223 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3224 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3225 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3226 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 3227 | joint="right_gripper_joint" | Configuration field | Sets joint to "right_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3228 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3229 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3230 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3231 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3232 | name="right_left_follower_base"&gt; | Configuration field | Sets name to "right_left_follower_base"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3233 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3234 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3235 | xyz="-1.11022302462516E-16 9.71445146547012E-17 0.0125" | Configuration field | Sets xyz to "-1.11022302462516E-16 9.71445146547012E-17 0.0125". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3236 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3237 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3238 | value="0.00131386586306608" /&gt; | Configuration field | Sets value to "0.00131386586306608" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3239 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3240 | ixx="6.52699410507909E-08" | Configuration field | Sets ixx to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3241 | ixy="-5.43271265229899E-26" | Configuration field | Sets ixy to "-5.43271265229899E-26". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3242 | ixz="4.56135752872843E-24" | Configuration field | Sets ixz to "4.56135752872843E-24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3243 | iyy="6.52699410507909E-08" | Configuration field | Sets iyy to "6.52699410507909E-08". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3244 | iyz="1.28521046604231E-25" | Configuration field | Sets iyz to "1.28521046604231E-25". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3245 | izz="1.46158303311816E-09" /&gt; | Configuration field | Sets izz to "1.46158303311816E-09" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3246 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3247 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3248 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3249 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3250 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3251 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3252 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3253 | filename="meshes/right_left_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3254 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3255 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3256 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3257 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3258 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3259 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3260 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3261 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3262 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3263 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3264 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3265 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3266 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3267 | filename="meshes/right_left_follower_base.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_follower_base.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3268 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3269 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3270 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3271 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3272 | name="right_left_follower_base_joint" | Configuration field | Sets name to "right_left_follower_base_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3273 | type="fixed"&gt; | Configuration field | Sets type to "fixed"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3274 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3275 | xyz="0.0125 -0.0495 0.105" | Configuration field | Sets xyz to "0.0125 -0.0495 0.105". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3276 | rpy="3.1416 -1.5708 -3.14" /&gt; | Configuration field | Sets rpy to "3.1416 -1.5708 -3.14" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3277 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3278 | link="right_gripper_base" /&gt; | Configuration field | Sets link to "right_gripper_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3279 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3280 | link="right_left_follower_base" /&gt; | Configuration field | Sets link to "right_left_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3281 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3282 | xyz="0 0 0" /&gt; | Configuration field | Sets xyz to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3283 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3284 | &lt;link | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3285 | name="right_left_follower_link"&gt; | Configuration field | Sets name to "right_left_follower_link"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3286 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3287 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3288 | xyz="0.0156768196643142 -0.00956362585431919 0.0118525785611193" | Configuration field | Sets xyz to "0.0156768196643142 -0.00956362585431919 0.0118525785611193". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3289 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3290 | &lt;mass | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 3291 | value="0.0071141706519937" /&gt; | Configuration field | Sets value to "0.0071141706519937" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3292 | &lt;inertia | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 3293 | ixx="6.69980474009144E-07" | Configuration field | Sets ixx to "6.69980474009144E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3294 | ixy="6.04528286677352E-07" | Configuration field | Sets ixy to "6.04528286677352E-07". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3295 | ixz="1.44701689178541E-10" | Configuration field | Sets ixz to "1.44701689178541E-10". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3296 | iyy="1.29213312630168E-06" | Configuration field | Sets iyy to "1.29213312630168E-06". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3297 | iyz="-8.86511562830393E-11" | Configuration field | Sets iyz to "-8.86511562830393E-11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3298 | izz="1.40646689564264E-06" /&gt; | Configuration field | Sets izz to "1.40646689564264E-06" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3299 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 3300 | &lt;visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3301 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3302 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3303 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3304 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3305 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3306 | filename="meshes/right_left_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3307 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3308 | &lt;material | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3309 | name=""&gt; | Configuration field | Sets name to ""&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3310 | &lt;color | Markup element | Defines or closes the color element. | Parsed by the owning manifest, model or markup loader. | color |
| 3311 | rgba="0.2078 0.2078 0.2078 1" /&gt; | Configuration field | Sets rgba to "0.2078 0.2078 0.2078 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3312 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 3313 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 3314 | &lt;collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3315 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3316 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3317 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3318 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3319 | &lt;mesh | Markup element | Defines or closes the mesh element. | Parsed by the owning manifest, model or markup loader. | mesh |
| 3320 | filename="meshes/right_left_follower_link.STL" /&gt; | Configuration field | Sets filename to "meshes/right_left_follower_link.STL" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3321 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 3322 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 3323 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3324 | &lt;joint | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3325 | name="right_left_follower_link_joint" | Configuration field | Sets name to "right_left_follower_link_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3326 | type="revolute"&gt; | Configuration field | Sets type to "revolute"&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3327 | &lt;origin | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3328 | xyz="0 0 0" | Configuration field | Sets xyz to "0 0 0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3329 | rpy="0 0 0" /&gt; | Configuration field | Sets rpy to "0 0 0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3330 | &lt;parent | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3331 | link="right_left_follower_base" /&gt; | Configuration field | Sets link to "right_left_follower_base" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3332 | &lt;child | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3333 | link="right_left_follower_link" /&gt; | Configuration field | Sets link to "right_left_follower_link" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3334 | &lt;axis | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 3335 | xyz="0 0 1" /&gt; | Configuration field | Sets xyz to "0 0 1" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3336 | &lt;limit | Markup element | Defines or closes the limit element. | Parsed by the owning manifest, model or markup loader. | limit |
| 3337 | lower="0" | Configuration field | Sets lower to "0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3338 | upper="1.155" | Configuration field | Sets upper to "1.155". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3339 | effort="1" | Configuration field | Sets effort to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3340 | velocity="2" /&gt; | Configuration field | Sets velocity to "2" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3341 | &lt;mimic | Markup element | Defines or closes the mimic element. | Parsed by the owning manifest, model or markup loader. | mimic |
| 3342 | joint="right_gripper_joint" | Configuration field | Sets joint to "right_gripper_joint". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3343 | multiplier="1" | Configuration field | Sets multiplier to "1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3344 | offset="0" /&gt; | Configuration field | Sets offset to "0" /&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3345 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3347 | &lt;link name="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3348 | &lt;joint name="head_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3349 | &lt;origin xyz="0.08684 0.0349 0.08245" rpy="-2.1792181  0.0 -1.57079633" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3350 | &lt;parent link="head_pitch_link" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3351 | &lt;child link="head_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3352 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3354 | &lt;link name="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 3355 | &lt;joint name="waist_booster_stereo_rgb_joint" type="fixed"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3356 | &lt;origin xyz="0.12037 0.035 -0.04486" rpy="-2.32128791 0 -1.570796" /&gt; | Markup element | Defines or closes the origin element. | Parsed by the owning manifest, model or markup loader. | origin |
| 3357 | &lt;parent link="trunk" /&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 3358 | &lt;child link="waist_booster_stereo_rgb_link" /&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 3359 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 3360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3361 | &lt;/robot&gt; | Markup element | Defines or closes the robot element. | Parsed by the owning manifest, model or markup loader. | robot |
| 3362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

