# Face recognition on Booster T2

Use the pretrained **SFace** model with a **local gallery of named reference photos**. Each person gets a folder. The folder name becomes the name the ROS node publishes when a live face matches a photo in that folder. **YuNet** finds faces and landmarks, **SFace** computes embeddings for matching, and optional **MobileFaceNet** scores visible expressions. [OpenCV face detection and recognition](https://docs.opencv.org/4.x/d0/dd4/tutorial_dnn_face.html) · [OpenCV Zoo expression model](https://github.com/opencv/opencv_zoo/tree/main/models/facial_expression_recognition)

## Run the five-second video demo

On the WSL installation where the demo is set up, run:

```bash
cd "$HOME/booster_t2_merged/Booster_T2/ros2_ws"
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception
source install/setup.bash

ros2 launch booster_t2_perception face_video_demo.launch.py \
  python_executable:="$HOME/booster_t2_ocr_venv/bin/python"
```

The fake camera loops the MP4 and publishes ROS images on `/face_demo/video`.
The face recognition node subscribes to that topic and opens **Camera Playback**
with **Demo Person 1** and **Demo Person 2** when their faces match. These are
demo labels. Click **Expression** to show each face's estimated expression and
0–100 score. Click it again to return to the names and match scores. Close the
window to stop both nodes.

The launch uses the local files below. Use `video_path:=…`, `gallery_dir:=…`,
or `models_dir:=…` to select different paths.

- `$HOME/.local/share/booster_t2/face_video_demo/face-playback-5s.mp4`
- `$HOME/.local/share/booster_t2/face_video_demo/gallery/`
- `$HOME/.local/share/booster_t2/models/`

The five-second excerpt is from [stock footage by Mikhail Nilov on Pexels](https://www.pexels.com/video/men-talking-while-looking-at-the-computer-monitor-7989728/).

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

1. Create one folder per person under `$HOME/.local/share/booster_t2/face_gallery`.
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
face_data="$HOME/.local/share/booster_t2"
mkdir -p "$face_data/models" "$face_data/face_gallery/Alex" "$face_data/face_gallery/Jamie"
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
face_data="$HOME/.local/share/booster_t2"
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

From the project repository root, build and source the ROS package.

```bash
cd Booster_T2/ros2_ws
source /opt/ros/kilted/setup.bash
colcon build --symlink-install --packages-select booster_t2_perception
source install/setup.bash

ros2 topic list -t
```

With your camera or simulator running, look for a color topic of type `sensor_msgs/msg/Image`. The default is `/camera/color/image_raw`. The current Gazebo RGB-D launch publishes color on `/boostercamera/head/rgb`. Use the camera's `ROS_DOMAIN_ID` in the launch and monitoring terminals.

### 3. Launch recognition

On this WSL installation the OCR virtual environment provides OpenCV 4.10, which was verified with the 2023 YuNet model. The launch argument runs the ROS executable through that interpreter.

```bash
face_data="$HOME/.local/share/booster_t2"
camera_topic=/camera/color/image_raw

ros2 launch booster_t2_perception face_recognition.launch.py \
  python_executable:="$HOME/booster_t2_ocr_venv/bin/python" \
  models_dir:="$face_data/models" \
  gallery_dir:="$face_data/face_gallery" \
  camera_topic:="$camera_topic" \
  playback:=true
```

For Gazebo, set `camera_topic=/boostercamera/head/rgb` before running the command.
Playback automatically loads the MobileFaceNet model when it is in
`models_dir` with the filename shown below. To use another location or to
enable expression scoring in headless mode, pass the model explicitly.

```bash
expression_model:="$face_data/models/facial_expression_recognition_mobilefacenet_2022july.onnx"
```

The startup log shows the number of enrolled identities and usable reference photos, the camera input topic, and the results topic.

### 4. Inspect and validate the output

In a second terminal, source Kilted and the same workspace overlay, then inspect the published JSON.

```bash
source /opt/ros/kilted/setup.bash
source "$HOME/booster_t2_merged/Booster_T2/ros2_ws/install/setup.bash"

ros2 topic echo /humanoid/perception/face_recognition --field data
```

The ROS message type is `std_msgs/msg/String`. Its `data` field contains JSON with the original camera frame ID and timestamp. A sample result with expression scoring enabled looks like this.

```json
{
  "schema": 1,
  "header": {
    "frame_id": "camera_color_optical_frame",
    "stamp": {"sec": 123, "nanosec": 456}
  },
  "image": {"width": 640, "height": 480},
  "face_count": 1,
  "faces": [
    {
      "name": "Alex",
      "similarity": 0.82,
      "score": 0.96,
      "bbox": {"x1": 190.0, "y1": 104.0, "x2": 343.0, "y2": 304.0},
      "expression": {
        "label": "happy",
        "score": 85.0,
        "happy_probability": 0.74,
        "sad_probability": 0.04
      }
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `faces[].name` | Enrolled folder label, or `null` if no reference met the threshold |
| `faces[].similarity` | Cosine similarity to the best reference photo, on a scale of −1 to 1 |
| `faces[].score` | YuNet's confidence that the bounding box contains a face |
| `faces[].expression.score` | Optional sadness-to-happiness score from 0 to 100 |
| `faces[].expression.label` | The model's leading visible expression class |

Check an enrolled person, a person outside the gallery, and an empty frame. You should see the expected folder label, `name: null`, and then `face_count: 0`, respectively. During development, the Kilted ROS topic test passed these three cases with test images.

## Troubleshoot enrollment and matching

| Symptom | Check |
| --- | --- |
| Startup reports no usable gallery photos | Verify the gallery path, the per-person folders, and whether the detector can see one clear face in each photo. Read the startup warnings for skipped files. |
| Startup fails while loading or running YuNet | Check the exact ONNX filenames and the `python_executable` value. Use the OpenCV 4.10 environment documented above on this WSL installation. |
| The node starts but the output is silent | Run `ros2 topic info "$camera_topic" --verbose` in the ROS terminal and confirm a publisher is present. Check that the camera, node, and monitoring terminal use the same ROS domain. |
| A recognized person is assigned the wrong name | Check which photos are in each folder, give the person a distinct folder label, and retest with fresh frames. Raise `match_threshold` if the node accepts too many incorrect matches. |
| The right face frequently returns `name: null` | Add usable reference photos from the angles and lighting the camera sees. Check similarity on both enrolled and unknown faces before lowering the match threshold. |
| A detected face has no expression field | Start the launch with `expression_model` set to the downloaded MobileFaceNet file. |

The launch file exposes paths and the camera topic. To tune the identity threshold explicitly, start the executable with ROS parameter overrides. Supply the same models and gallery paths as above.

```bash
ros2 run --prefix "$HOME/booster_t2_ocr_venv/bin/python" \
  booster_t2_perception face_recognition_node --ros-args \
  -p models_dir:="$face_data/models" \
  -p gallery_dir:="$face_data/face_gallery" \
  -p camera_topic:="$camera_topic" \
  -p match_threshold:=0.60
```

A higher threshold makes the node require a closer reference match. Use a separate test image for every person and some unenrolled faces when choosing a value for your camera. Photo playback produced a match during validation. Treat the published name as a similarity-based recognition result.
