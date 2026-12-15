# Safety and limitations

Integrated SIM, SHADOW and REAL launches own no physical command publisher.
The separate commissioning launcher requires explicit motion configuration
and an expiring permit, fresh map and pose, depth clearance, an exclusive
velocity publisher, and the existing SDK bridge's execution gates.

Use vendor procedures for stopping and mode transitions. Recorded simulated
joints have no approved physical mapping. Stationary scan uses only known
simulated head joints. Dynamic obstacles, stairs and drop-offs require
additional sensing and physical validation.
