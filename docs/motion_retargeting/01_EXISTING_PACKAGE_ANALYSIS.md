# Existing package analysis

bvh.py parses a one-root hierarchy into ordered channels and frame rows, then computes FK. upper_body.py fits arms and head; lower_body.py fits legs with bounded least squares and reconstructs base height. whole_body.py resamples arms to the leg timeline. The ROS node drives a MuJoCo kinematic viewer, and the Tk browser queries catalog labels. Live pose uses another node. The added batch entry point reuses those solvers; none of them is a physical actuator adapter.
