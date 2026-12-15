# Motion validation

The batch checks finite arrays, sample spacing, correct model joint addresses, known names and model position limits. It rejects malformed output instead of silently clipping. Existing solver bounds and any head clipping affect fit quality; generated motion needs residual/contact reporting and velocity/acceleration checks before any stronger claim. Classify each step separately: parsed, fitted, kinematic preview, dynamic candidate, physical review.
