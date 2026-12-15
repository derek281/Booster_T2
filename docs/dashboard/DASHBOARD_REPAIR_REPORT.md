# Dashboard repair report

## Repaired execution paths

- Removed automatic bridge and SDK action process startup from the dashboard launcher. ROS monitoring initializes the observation node without physical teleop or motion RPC transport. Guarded control remains a deliberately selected profile with external processes.
- Added backend environment profiles and a persistent browser label. Demonstration, simulator IPC, simulator ROS, and physical observation now report their provenance. Simulator POST requests are limited to simulator profiles and the selected virtual Booster T2.
- The simulation profile can run without ROS. Simulation-ROS reads actual project ROS camera/joint/status streams in the existing manager. Added an explicit simulator IPC directory for concurrent isolated runs.
- Added physical exploration monitoring, simulated scan status, and OCR observation. The API avoids claiming sample availability from topic discovery alone. A separate standalone BVH runtime continues to own actual preview playback.
- Fixed unresolved dashboard port guidance and forwarded the actual requested port. ROS sensor import preflight can use the already-installed Ubuntu NumPy when an isolated venv hides it. System packages are appended after the venv, avoiding the incompatible system typing_extensions observed during validation.
- Updated architectural assertions for the legitimate separation between robot mapping and Gazebo-only controls, and used the existing design tokens for route styling.

## Intentionally still partial

Articulated in-browser physical 3D replay, direct physical navigation controls, Sim-to-Real capture management, an in-browser BVH animation viewer and full integrated hardware commissioning were not completed. The visible simulator window is its native Gazebo 3D scene captured for the browser. Existing physical model renders stay static. The motion library lists verified batch manifest entries and gives a standalone MuJoCo launch command. The exploration panel reads data and sends no physical goals.


[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
