# MuJoCo validation

In an authorized offline simulation session, start the dedicated walk tool and confirm the model and policy paths, joint order and actuator order, simulation timestep and policy period. Observe one standing, forward, turning and stop phase. Record body position, orientation, fall state, command timestamps and latest joint velocity. Verify that expected travel corresponds to the selected body axes and that command silence returns to standing.

Use a fixed replay and distinguish headless timing from visualization timing. Follow this with a Gazebo RGB-D map test and verify that stamped poses match during translation/turn. Actual gait stability, floors, actuator load and primary safety behavior on hardware are not verified by this run. This documentation pass ran no simulator.
