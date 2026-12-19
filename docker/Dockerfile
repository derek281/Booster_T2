FROM node:22-bookworm-slim AS node
FROM osrf/ros:kilted-desktop-noble

# Model files are supplied by Compose as a separate build context. The source
# checkout remains bind-mounted at runtime, outside the image.
COPY --from=perception_models / /opt/booster-t2/models/
RUN test -s /opt/booster-t2/models/yolov8n.pt && \
    test -s /opt/booster-t2/models/yolov8n-seg.pt && \
    test -s /opt/booster-t2/models/yolo26m-objv1-150.pt && \
    test -s /opt/booster-t2/models/fastener_yoloe11s_prompts.npy && \
    test -d /opt/booster-t2/models/PP-OCRv5_mobile_det && \
    test -d /opt/booster-t2/models/PP-OCRv5_mobile_rec

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    build-essential cmake git pkg-config python3-colcon-common-extensions python3-venv python3-pip \
    python3-numpy python3-scipy python3-opencv python3-pil.imagetk python3-tk python3-yaml python3-matplotlib \
    iproute2 ffmpeg v4l-utils libegl1 libgl1 libgl1-mesa-dri libglfw3 libosmesa6 \
    ros-kilted-cv-bridge ros-kilted-image-transport ros-kilted-image-transport-plugins \
    ros-kilted-camera-info-manager ros-kilted-vision-opencv ros-kilted-message-filters \
    ros-kilted-robot-state-publisher ros-kilted-tf2-tools ros-kilted-rosbag2 \
    ros-kilted-rtabmap-launch ros-kilted-rtabmap-slam ros-kilted-rtabmap-odom \
    ros-kilted-rtabmap-sync ros-kilted-rtabmap-util ros-kilted-rtabmap-viz ros-kilted-ros-gz \
    ros-kilted-gz-tools-vendor ros-kilted-rviz2 ros-kilted-rqt ros-kilted-rqt-image-view \
    ros-kilted-navigation2 ros-kilted-nav2-bringup ros-kilted-slam-toolbox \
    ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner ros-kilted-nav2-lifecycle-manager \
    ros-kilted-rosidl-default-generators ros-kilted-ament-cmake-python \
    && rm -rf /var/lib/apt/lists/*

COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules/npm /usr/local/lib/node_modules/npm
RUN ln -s ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm && npm --version
RUN --mount=type=bind,source=requirements.txt,target=/tmp/requirements.txt \
    python3 -m venv --system-site-packages /opt/dashboard && \
    /opt/dashboard/bin/pip install --no-cache-dir -r /tmp/requirements.txt && \
    bash -c 'source /opt/ros/kilted/setup.bash && /opt/dashboard/bin/python -c "import fastapi, uvicorn, pydantic, rclpy, cv2; print(\"Dashboard Python dependencies OK\")"'

# Keep ROS Python bindings and Ubuntu OpenCV in the dashboard environment.
# Vision libraries with their own OpenCV wheels live in a separate environment.
RUN python3 -m venv --system-site-packages /opt/vision && \
    /opt/vision/bin/pip install --no-cache-dir ultralytics mediapipe mujoco && \
    /opt/vision/bin/python -c 'from importlib.metadata import version; [print(name, version(name)) for name in ("ultralytics", "mediapipe", "mujoco")]'

ENV HOME=/home/ubuntu
RUN (id ubuntu || useradd -m -u 1000 -s /bin/bash ubuntu) && test "$(id -u ubuntu)" = 1000 && \
    echo 'source /opt/ros/kilted/setup.bash' >> /home/ubuntu/.bashrc && \
    echo 'if [ -f ros2_ws/install/local_setup.bash ]; then source ros2_ws/install/local_setup.bash; fi' >> /home/ubuntu/.bashrc
USER 1000:1000
WORKDIR /workspace/Booster_T2
CMD ["sleep", "infinity"]
