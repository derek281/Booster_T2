# Dashboard

Keep health, live camera and physical-command capability separate. The wrapper and the ROS adapter affect motion in different ways. A command-free UI must eliminate writers and action clients and visibly deny execution.

## Individual requirements

- [DASH-ADD-001 Default ROS wrapper to execution off](requirements/DASH-ADD-001_DEFAULT_ROS_WRAPPER_TO_EXECUTION_OFF.md) (REQUIRED)
- [DASH-ADD-002 Add command-free dashboard observation profile](requirements/DASH-ADD-002_ADD_COMMAND_FREE_DASHBOARD_OBSERVATION_PROFILE.md) (REQUIRED)
- [DASH-ADD-003 Display stale state separately from backend reachability](requirements/DASH-ADD-003_DISPLAY_STALE_STATE_SEPARATELY_FROM_BACKEND_REACHABILITY.md) (RECOMMENDED)
