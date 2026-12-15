# Sim-to-Real fundamentals

**Kinematics** describes configurations and motion without applied forces. Forward kinematics maps joints and the floating base into link poses. Inverse kinematics finds a configuration that approximates desired end-effector poses under constraints.

**Dynamics** includes mass, inertia, actuation, contact and external force. The simulated robot and physical robot can respond differently to the same reference because these quantities differ. Nominal rigid-body dynamics are $M(q)\ddot q + h(q,\dot q) = S^T\tau + J_c^T f_c$. The generalized coordinates $q$ include the unactuated floating base; $S$ selects driven joints. A pose replay does not demonstrate balance or contact feasibility.

Sim-to-Real is the process of validating an interface, observation or control method across those differences. In this project the recommended object to transfer is **walking intent** in base-frame m/s and rad/s. The vendor controller remains responsible for supported gait and actuation. A separate state comparison checks whether physical sensing satisfies the assumed contract.
