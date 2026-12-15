# Joint mapping

Upper-body mapping searches explicit aliases such as leftarm, leftforearm and lefthand; lower-body mapping searches leftupleg, leftleg and leftfoot and right-hand counterparts. Chest and head are explicit requirements for upper mode. Duplicate aliases or missing source joints require a profile decision. Use robot joint names and model-derived qpos addresses, not presumed physical indices. The first batch release selects the existing Y-up solver by mode and categorizes other skeletons as unsupported.
