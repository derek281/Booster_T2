# Exploration and route preview

For the current Docker setup, build and start the workspace using [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md). Run ROS commands in the `dev` container after sourcing `/opt/ros/kilted/setup.bash` and `/workspace/Booster_T2/ros2_ws/install/local_setup.bash`. The walking T2 workflow requires separate policy assets and runtime setup; see [Docker scenarios](DOCKER_SCENARIOS.md#virtual-booster-t2-slam-and-dashboard).


Use `enable_exploration:=true` with integrated bringup to publish a frontier
route without connecting that route to motion. The planner selects a known
free approach near unknown cells and checks the configured clearance.
`/booster_t2/autonomy/observed_area_m2` reports known grid area.
Call `/booster_t2/autonomy/cancel` or `/booster_t2/autonomy/start` with
`std_srvs/srv/Trigger` to control the frontier mission.

For the moving virtual T2, run `tools/run_t2_walk.sh --gazebo --explore --dashboard`
from the project root. For physical autonomy use the separately authorized
[supervised procedure](physical_t2.md#automatic-exploration-on-a-single-level).
A frontier route is not evidence of safe real-world traversability.
