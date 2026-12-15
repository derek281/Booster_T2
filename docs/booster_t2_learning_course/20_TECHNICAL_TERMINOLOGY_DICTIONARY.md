# Technical terminology dictionary

**SDK.** Software Development Kit · client APIs and types; see the native bridge. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**API.** Application Programming Interface · callable contract such as the dashboard HTTP route. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**RPC.** Remote Procedure Call · service-like operation across a transport boundary. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**DDS.** Data Distribution Service · discovery and typed data transport. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**RMW.** ROS Middleware · ROS abstraction used to connect DDS-backed graph entities. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**QoS.** Quality of Service · endpoint policies for reliability, retention and queues. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**SLAM.** Simultaneous Localization and Mapping · joint estimation of environment and pose. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**ICP.** Iterative Closest Point · registration by repeatedly pairing points and estimating a transform. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**RGB-D.** Red Green Blue and Depth · color pixels with depth measurements. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**VO.** Visual Odometry · incremental motion estimated from vision. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**VIO.** Visual–Inertial Odometry · joint visual and inertial estimation; check configuration before assigning it to a node. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**TF.** Transform system · time-indexed coordinate relationships. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**URDF.** Unified Robot Description Format · robot links and joints. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Xacro.** XML macro processor commonly used to produce URDF; verify asset path. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**DOF.** Degrees of freedom · independent coordinates. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**IMU.** Inertial Measurement Unit · angular velocity and acceleration data. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**CUDA.** NVIDIA GPU execution platform; deployment backend availability is host dependent. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**TensorRT.** NVIDIA inference optimizer/runtime; model engine is platform/version dependent. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**ONNX.** Open Neural Network Exchange · model interchange representation. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**YOLO.** You Only Look Once · external object detector family. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**OCR.** Optical Character Recognition · extracting text from images. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Nav2.** Navigation2 · ROS navigation framework; the in-project simulated frontier controller is a separate planner. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**A*.** A-star · best-first shortest-path search using accumulated cost plus a heuristic. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**EKF.** Extended Kalman Filter · estimation using local linearization of nonlinear models; general theory unless a config enables it. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**PID.** Proportional–Integral–Derivative control · error and time-history feedback. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**IK.** Inverse kinematics · compute joint coordinates for a geometric target. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**FK.** Forward kinematics · compute link poses from joint values. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Callback.** Function invoked by an event, such as an image arrival. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Executor.** ROS callback dispatcher. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Publisher.** Entity offering typed samples. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Subscriber.** Entity requesting typed samples. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**LaunchConfiguration.** Deferred lookup of a launch value. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Namespace.** Naming scope. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Remapping.** Run-time graph name substitution. [Related lesson](06_ROS2_FUNDAMENTALS.md)

**Serialization.** Encoding a structured message into transport bytes. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Inference.** Applying trained weights to input data. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Retargeting.** Adapting recorded or estimated motion to a different body model. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Sim-to-Real.** Handling mismatches between modeled and measured operation. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Frontier.** Boundary between known free and unknown map regions. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Costmap.** A grid of navigation costs, often including obstacle inflation. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Odometry.** Incremental motion estimate that can drift. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Localization.** Estimating pose relative to a reference or existing map. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Loop closure.** Recognizing a prior place and adding a pose constraint. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)

**Pose graph.** Graph of poses and relative constraints. [Related lesson](21_ALGORITHM_AND_EQUATION_REFERENCE.md)
