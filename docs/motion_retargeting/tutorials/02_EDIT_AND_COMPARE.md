# Tutorial 2 — Trim and compare two clips

1. Preserve the complete hierarchy and channel declarations of a copied clip.
2. Keep rows from the desired interval, set Frames to the new row count, and preserve Frame Time unless deliberately resampling.
3. Batch the original and the edit under different paths. Compare exported durations and joint trajectories for the same model and mode.
4. Preview each in MuJoCo. Check boundary velocity as well as geometry before joining clips. A jump in frame values is a discontinuity, not a valid transition.
5. Save the edited source and note the input hash and chosen frame range. No physical data or command is needed.
