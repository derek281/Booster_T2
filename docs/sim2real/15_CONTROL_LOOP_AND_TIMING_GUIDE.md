# Control loop and timing

The policy period equals the physics timestep multiplied by decimation. This is asserted in WalkController.verify_model_order. Callback frequencies and intended control periods need independent measurements. For sample age use the selected common source clock; for time since receipt use a steady/monotonic clock. A backwards time jump invalidates observation history, and a paused sim clock should not make a receipt lease infinite.

The capture timer runs at nominal 20 ms on a steady clock and can consume multiple due samples before publishing the latest selected preview. It is not a physical control loop. The C++ bridge wall watchdog is separate from physical actuation and shares callback execution with SDK requests; see the blocker audit. Test overrun, SDK delay and stalled executor in a disconnected/mock profile.
