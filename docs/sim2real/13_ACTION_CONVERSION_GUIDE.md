# Action conversion

A normalized action may mean position offsets, target torques or a higher-level intent. Inspect the actual policy contract. For a position-offset policy the modeled target often resembles $q^{ref}=q^0+k a$, with calibrated order and joint-specific scale $k$. That is an illustrative simulation calculation and cannot authorize physical actuator playback.

The preferred platform handoff is a stamped planar body-frame request $(v_x, v_y, \omega_z)$ with finite values and qualified bounds. Optional configuration may bound rate changes $|u_k-u_{k-1}|\leq r\Delta t$, but a timeout or loss of permission must take the approved stop path. The mock example rejects invalid values and logs allowed requests. It never publishes Twist to the vendor bridge.
