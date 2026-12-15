# Exploration and route preview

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
