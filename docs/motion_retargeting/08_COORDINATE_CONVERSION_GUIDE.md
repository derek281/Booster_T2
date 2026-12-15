# Coordinate conversion

The current solvers assume Y-up BVH, infer horizontal left from the rest skeleton, and construct forward from a cross product. Model coordinates use forward/left/up in that basis. Rotation changes both frames through basis conjugation; positions include translation/scale. Never infer absolute units from numbers alone. Source scale in original ASF/AMC is not a proof of scale in a converted BVH. Verify calibration before using absolute root travel or timing.
