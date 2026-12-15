# Fault · Goal accepted, no path returned

**What you see.** Action acceptance does not mean computation succeeds. Adapter warns on unsuccessful result.

**Read-only investigation.** Inspect result logs, goal frame, costmap and planner lifecycle.

**Resolution and acceptance.** Expose path computation reason and cancellation separately. Repeat first on the preview graph or mock evidence. A physical recovery needs separately verified conditions.

[rgbd_navigation_goal.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/rgbd_navigation_goal.py) · [Related chapter](../13_NAV2_CONFIGURATION_GUIDE.md)
