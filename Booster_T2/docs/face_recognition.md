# Face recognition on Booster T2

Use the pretrained **SFace** model with a **local gallery of named reference photos**. Each person gets a folder. The folder name becomes the name the ROS node publishes when a live face matches a photo in that folder. **YuNet** finds faces and landmarks, **SFace** computes embeddings for matching, and optional **MobileFaceNet** scores visible expressions. [OpenCV face detection and recognition](https://docs.opencv.org/4.x/d0/dd4/tutorial_dnn_face.html) · [OpenCV Zoo expression model](https://github.com/opencv/opencv_zoo/tree/main/models/facial_expression_recognition)

## Current Docker workspace and video demo

Run Docker commands on the WSL host from `~/Booster_T2`, where `compose.yaml` lives. The project is mounted at `/workspace/Booster_T2` inside the `dev` container. ROS 2 Kilted is installed inside that container. See the [complete Docker build and run guide](../../docker/BUILD_AND_RUN_GUIDE.md).

Build the image and workspace once. The bridge needs the native core library:

```bash
cd "$HOME/Booster_T2"
sudo docker compose up -d --build dev
sudo docker compose exec dev bash -lc 'cd /workspace/Booster_T2 && cmake -S . -B build && cmake --build build --target booster_t2_core --parallel 2 && source /opt/ros/kilted/setup.bash && cd ros2_ws && CMAKE_BUILD_PARALLEL_LEVEL=2 colcon build --executor sequential --symlink-install --cmake-args -DBUILD_TESTING=OFF'
```

Put an actual MP4 at `~/Booster_T2/Booster_T2/data/perception/demo.mp4`, the YuNet and SFace ONNX files under `data/perception/models/`, and reference photos under `data/perception/gallery/PersonName/`. The demo video and face weights are not bundled. Check these files before launching:

```bash
sudo docker compose exec dev bash -lc 'test -s /workspace/Booster_T2/data/perception/demo.mp4 && test -s /workspace/Booster_T2/data/perception/models/face_detection_yunet_2023mar.onnx && test -s /workspace/Booster_T2/data/perception/models/face_recognition_sface_2021dec.onnx && find /workspace/Booster_T2/data/perception/gallery -type f | head'
```

Run the video demo in a host terminal:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception face_video_demo.launch.py video_path:=/workspace/Booster_T2/data/perception/demo.mp4 models_dir:=/workspace/Booster_T2/data/perception/models gallery_dir:=/workspace/Booster_T2/data/perception/gallery'
```

The fake camera publishes `/face_demo/video`; the recognition node publishes `/humanoid/perception/face_recognition`. In another host terminal, start the dashboard using the [Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md#fake-camera-video-and-dashboard). The node's optional local playback window needs a working WSLg display. Use Ctrl+C to stop the launch. The old `$HOME/booster_t2_merged` path and `$HOME/booster_t2_ocr_venv` interpreter are host paths and do not work in this container.

## Enroll people from camera playback

Follow the [model and launch setup](#set-up-and-run-on-ros-2-kilted), and add
`playback:=true` to the launch command. The window can start with an empty
gallery and creates the gallery directory if needed.

1. **Camera playback** draws a box around each detected face. An enrolled face
   shows its saved name and cosine match score. An unknown face shows its
   temporary number when the node captures a reference and displays the
   detector score. The **Expression** toggle switches all face labels to their
   visible expression and score, from 0 toward sadness to 100 toward happiness.
2. **Camera status** shows the input topic, feed freshness, frame dimensions,
   processed rate, and the counts of visible faces and enrolled identities.
3. **Name people** lists everyone enrolled in the active gallery and any
   unknown people with captured photos. Click a person's row or its photo
   count to see their thumbnails under **Reference photos**. For an unknown
   person, review the photos, enter a name, and click **Save name**. To change a saved name
   such as **Demo Person 1**, select it, edit the prefilled text, and click
   **Rename**. The next matching frame uses the new name, and the reference
   photos stay with that person after a restart. **Discard** clears an
   unknown group's pending photos.

The node collects up to five distinct photos per pending identity. On saving,
these photos become references in a folder with the supplied name and are
available after a restart. The explorer holds pending photos for the current
session. A name already used in the gallery requires a different label.

## Enroll people from existing photos

1. Create one folder per person under `~/Booster_T2/Booster_T2/data/perception/gallery`.
2. Put that person's reference photos directly inside their folder. The node accepts JPG, JPEG, and PNG files. Start with one clear, front-facing photo, then add a few clear photos with slight changes in angle or lighting.
3. Use one visible face per photo. Test each enrolled person with a new photo or a live camera frame so you can check recognition on an image outside the gallery.
4. Restart the node after adding, removing, replacing, or renaming a reference. It rebuilds the gallery at startup.

```text
face_gallery/
├── Alex/
│   ├── front.jpg
│   └── slight-left.jpg
└── Jamie/
    ├── front.jpg
    └── slight-right.png
```

Here, any accepted match to a photo under `Alex/` produces `"name": "Alex"`. The file name can describe the photo without affecting the published name. For two people with the same first name, use distinct folder labels such as `Alex Chen` and `Alex Rivera`. To change a published name, rename the folder and restart the node.

Create the gallery and model directories in WSL, then copy your actual reference photos into the folders you create.

```bash
face_data="$HOME/Booster_T2/Booster_T2/data/perception"
mkdir -p "$face_data/models" "$face_data/gallery/Alex" "$face_data/gallery/Jamie"
```

## How recognition works

```mermaid
flowchart TD
    A["Named gallery folders"] --> B["YuNet and SFace enroll each reference photo"]
    B --> C["In-memory embeddings paired with folder names"]
    D["ROS color image"] --> E["YuNet finds faces and landmarks"]
    E --> F["Align and crop each face"]
    F --> G["SFace embedding"]
    G --> H["Cosine similarity against gallery embeddings"]
    C --> H
    H --> I["Best name or null"]
    F --> J["Optional expression classification"]
    I --> K["JSON result for the source frame"]
    J --> K
```

- **Enrollment.** YuNet detects the face and its landmarks. SFace aligns the crop and converts it into an embedding, a vector describing facial features. The node normalizes it to length 1 and keeps one embedding per usable photo, paired with the folder name. It skips photos without exactly one usable face. Startup requires at least one usable reference. [Gallery loader](../ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py#L108)
- **Live detection.** The node converts the ROS image into OpenCV BGR and runs YuNet at the input image size. YuNet's default detection threshold is `0.70`. The result contains a bounding box in source-image pixels. The camera subscription uses best-effort delivery and queues one image, so frames can be skipped when inference falls behind. [Camera callback](../ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py#L135)
- **Name matching.** The node computes a normalized SFace embedding for each aligned face and takes its dot product with each gallery embedding. These values are cosine similarities. It chooses the reference with the highest similarity and publishes its folder name when the score is at least `0.55`. Otherwise it publishes `"name": null`. Each frame is evaluated independently. [Matching logic](../ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py#L149)
- **Expression.** With the optional expression model enabled, the aligned crop also goes to MobileFaceNet. The node reports the highest-scoring expression class and the score `50 + 50 × (P(happy) − P(sad))`. The scale goes from 0 toward sadness to 100 toward happiness. Equal happy and sad probabilities yield 50, including when another class has the highest score. Treat this as an estimate of the visible expression. [Expression scoring](../ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py#L22)

## Set up and run on ROS 2 Kilted

### 1. Put the models in place

Use existing copies of the following files or download them from OpenCV Zoo.

| File | Purpose |
| --- | --- |
| `face_detection_yunet_2023mar.onnx` | Face detection and landmarks |
| `face_recognition_sface_2021dec.onnx` | Face embeddings for matching |
| `facial_expression_recognition_mobilefacenet_2022july.onnx` | Optional expression labels and scoring |

[YuNet model](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) · [SFace model](https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface) · [Expression model](https://github.com/opencv/opencv_zoo/tree/main/models/facial_expression_recognition)

If you need the models, run these commands in WSL. The last download is for expression scoring.

```bash
face_data="$HOME/Booster_T2/Booster_T2/data/perception"
mkdir -p "$face_data/models"
zoo="https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models"

curl -fL "$zoo/face_detection_yunet/face_detection_yunet_2023mar.onnx" \
  -o "$face_data/models/face_detection_yunet_2023mar.onnx"
curl -fL "$zoo/face_recognition_sface/face_recognition_sface_2021dec.onnx" \
  -o "$face_data/models/face_recognition_sface_2021dec.onnx"
curl -fL "$zoo/facial_expression_recognition/facial_expression_recognition_mobilefacenet_2022july.onnx" \
  -o "$face_data/models/facial_expression_recognition_mobilefacenet_2022july.onnx"
```

### 2. Build and choose the camera topic

Use the Docker build commands in [Current Docker workspace and video demo](#current-docker-workspace-and-video-demo). Check topics from the WSL host:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 topic list -t'
```

Choose a color topic of type `sensor_msgs/msg/Image`. The default is `/camera/color/image_raw`; the Gazebo RGB-D launch publishes `/boostercamera/head/rgb`. Ensure both processes use the same `ROS_DOMAIN_ID`.

### 3. Launch recognition

For an existing camera publisher, use this host command. The gallery can be empty only if you intend to enroll through the playback UI; otherwise add photos first.

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_perception face_recognition.launch.py models_dir:=/workspace/Booster_T2/data/perception/models gallery_dir:=/workspace/Booster_T2/data/perception/gallery camera_topic:=/camera/color/image_raw playback:=true'
```

Set `camera_topic:=/boostercamera/head/rgb` for the Gazebo camera. The optional expression model can be enabled by adding `expression_model:=/workspace/Booster_T2/data/perception/models/facial_expression_recognition_mobilefacenet_2022july.onnx` after placing that file in the models directory.

### 4. Inspect the output

In another host terminal:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 topic echo /humanoid/perception/face_recognition --field data'
```

The topic is `std_msgs/msg/String` with JSON containing detected faces, their gallery names when matched, and optional expression results. An empty frame reports `face_count: 0`. If there is no output, verify the camera publisher and topic name first.

## Troubleshoot enrollment and matching

| Symptom | Check |
| --- | --- |
| Startup reports no usable gallery photos | Verify the gallery path, the per-person folders, and whether the detector can see one clear face in each photo. Read the startup warnings for skipped files. |
| Startup fails while loading or running YuNet | Check the exact ONNX filenames and the `python_executable` value. Check OpenCV support in the container with `sudo docker compose exec dev python3 -c "import cv2; print(cv2.__version__, hasattr(cv2, 'FaceDetectorYN'), hasattr(cv2, 'FaceRecognizerSF'))"`. |
| The node starts but the output is silent | Run `ros2 topic info "$camera_topic" --verbose` in the ROS terminal and confirm a publisher is present. Check that the camera, node, and monitoring terminal use the same ROS domain. |
| A recognized person is assigned the wrong name | Check which photos are in each folder, give the person a distinct folder label, and retest with fresh frames. Raise `match_threshold` if the node accepts too many incorrect matches. |
| The right face frequently returns `name: null` | Add usable reference photos from the angles and lighting the camera sees. Check similarity on both enrolled and unknown faces before lowering the match threshold. |
| A detected face has no expression field | Start the launch with `expression_model` set to the downloaded MobileFaceNet file. |

The launch file exposes paths and the camera topic. To tune the identity threshold explicitly, start the executable with ROS parameter overrides. Supply the same models and gallery paths as above.

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 run booster_t2_perception face_recognition_node --ros-args -p models_dir:=/workspace/Booster_T2/data/perception/models -p gallery_dir:=/workspace/Booster_T2/data/perception/gallery -p camera_topic:=/camera/color/image_raw -p match_threshold:=0.60'
```

A higher threshold makes the node require a closer reference match. Use a separate test image for every person and some unenrolled faces when choosing a value for your camera. Photo playback produced a match during validation. Treat the published name as a similarity-based recognition result.
