# Dashboard integration

Simulation window capture and measured state are served by the backend from local runtime files. Simulator buttons route to the virtual walking controller over its local command channel. Physical Teleoperation uses a separate ROS adapter that creates velocity, deadman and execute publishers and may set up action RPC. The full ROS wrapper also requests an SDK-enabled bridge. First hardware observation should be command-free CLI/RViz.

For a future dashboard Sim-to-Real pane, show capture/preview mode, sample age, mismatch reason, route state and authorization source as separate fields. The current capture status is a String and does not attest to physical controller readiness. The mock guide intentionally does not connect an execution button.
