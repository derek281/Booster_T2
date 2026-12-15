# Dynamic simulation

Assigning qpos and running forward kinematics is useful for geometry and timing. A physical feasibility test requires driving supported actuators in mujoco physics time with contact, realistic limits and appropriate controls. Check falls, torque demand, floor intersection, slip, contact timing and support polygon or dynamic stability. The existing walking simulator is a separate controller validation path, not an arbitrary BVH dynamics validator.

The new trajectory inspection tool can reset the first exported pose and step a free-base MuJoCo model under gravity with zero control inputs. It reports the resulting vertical displacement and simulation time. Separately, the kinematic inspection checks configured collision contacts at discrete exported poses. It does not infer clearances between poses or contacts that the model has disabled. Treat an empty contact field as absence of a reported contact in the sampled poses.

[Offline inspection command](31_COMPLETE_COMMAND_REFERENCE.md#create-blend-and-inspect-a-new-motion)
