# Autonomous exploration integration

The walking simulator consumes the mapped corridor through the virtual frontier planner. The physical frontier node evaluates a fresh occupancy map, pose, depth and starting clearance before making a preview. A reachable unknown boundary is approached through observed free cells. The planner output expresses walking intent, not joint or policy actions.

Review its interactions with SDK bridge, dashboard, manual controller and watchdog. The existing writer-count check is not global arbitration. A separate qualified owner must bind source identity, permit and candidate freshness. Use /booster_t2/autonomy/path and /booster_t2/autonomy/preview_cmd_vel for read-only inspection. The proposed fixture accepts TwistStamped; an offline adapter must stamp a candidate at observation time and never remap a preview into a vendor input on a hardware graph.
