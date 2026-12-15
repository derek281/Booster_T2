# Algorithms and equations

An algorithm chapter explains what problem the computation solves, what it receives, how the output is used and when the assumptions fail. The project often orchestrates external implementations.

| Concept | Equation and example | Local evidence / limitation |
|---|---|---|
| Pinhole projection | X=(u−cx)Z/fx, Y=(v−cy)Z/fy. Image coordinates u,v and principal point cx,cy are pixels; focal lengths fx,fy are pixels, Z is meters. For u=420,cx=320,fx=500,Z=2, X=0.4 m. | [rgbd_mapping.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py) configures the streams. Back-projection requires calibrated aligned inputs. |
| RGB-D odometry | Estimate relative rotations and translations from matched observations; integrate poses by composition. A 0.02 m bias over 50 steps can grow to 1 m. | [slam.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py) selects the source. Verify the external odometry package and exact mode. |
| ICP theory | Minimize Σ‖Rpᵢ+t−qᵢ‖² for paired source/target points pᵢ,qᵢ. A +0.10 m translation corrects a 0.10 m shift for fixed correspondences. | External algorithm; confirm an ICP executable before attributing it to a running profile. |
| Pose graph and loop closure | Minimize Σ eᵢⱼᵀΩᵢⱼeᵢⱼ, residual e between measured and estimated relative pose with weight Ω. A valid loop can redistribute accumulated error. | External RTAB-Map. False closure and repetitive corridors can distort reconstruction. |
| Occupancy grid | Index floor((x−x₀)/r), x₀ origin and r resolution. −0.01 m at r=.05 is column −1. | [frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py). Unknown is missing evidence. |
| Frontier and path search | Frontier touches unknown space and lies in a reachable component. A* illustrative priority f=g+h, accumulated cost g and estimate h. For g=3 and h=4, f=7. | [frontier_route.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/frontier_route.py) and [t2_frontier_explorer.py](../../Booster_T2/tools/t2_frontier_explorer.py). Inspect concrete route functions before generalizing a particular search or motion policy. |
| Object-box IoU | IoU=intersection/union. Areas 40 and 50 with overlap 20 yield 20/70≈.286. | [yolo_node.py](../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py). Model layers and weights belong to installed artifacts; inspect local postprocessing for its actual suppression strategy. |
| Face similarity | Cosine is (a·b)/(‖a‖‖b‖); unit vectors (1,0) and (0.6,0.8) give 0.6. | [face_recognition_node.py](../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py). Similarity, probability and the expression score are distinct quantities. |
| Forward kinematics | Tᴬᶜ=TᴬᴮTᴮᶜ composes ordered transforms. Applying 90° yaw to (1,0) gives (0,1). | [bvh.py](../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/bvh.py). Inspect BVH rotation channels and convert degrees. |
| Retiming | tᵢ=iΔt, i frame index, Δt period. At 120 Hz nine frame intervals take 0.075 s. | [batch.py](../../Booster_T2/ros2_ws/src/booster_t2_retarget/booster_t2_retarget/batch.py). Joint limits and stability are separate from time-grid validity. |
| Sim-to-Real timing | Δt=t_receive−t_capture when clocks share a reference. 1.01−1.00=10 ms. | [capture.py](../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py). A negative result can signal unsynchronized clocks, rather than speed. |

An offline mini-example calculates projection and grid coordinates; it assumes calibrated aligned depth and an axis-aligned grid.

```python
from math import floor
u, cx, fx, z = 420, 320, 500, 2.0
x = (u - cx) * z / fx
print(x, floor(x / 0.05))
```

For internal RTAB-Map architecture and experimental assumptions use the primary paper. [Labbé and Michaud RTAB-Map paper](https://arxiv.org/abs/2403.06341)
