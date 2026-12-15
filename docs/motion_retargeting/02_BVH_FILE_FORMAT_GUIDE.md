# BVH file format

HIERARCHY stores ROOT, JOINT and End Site blocks. OFFSET is the static translation relative to the parent; CHANNELS count and order determine columns in MOTION. Frames and Frame Time determine shape and spacing. A nonempty clip needs finite offsets, positive frame time and exactly the declared number of values. Record rotation order: Zrotation Xrotation Yrotation is not interchangeable with XYZ. End sites add useful limb endpoints but the current parser discards their offsets after reading them.
