# Perception · Programming Concepts

Identify what happens immediately, what depends on an event, and what initializes once.

[ocr_node.py](../../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · lines 216–225 in the inspected worktree.

```python
    def image_callback(self, message):

        # Store only the newest received frame.

        with self.condition:

            if not self.running:
                return

            self.received_frames += 1
```

A declaration establishes names or state. A callback/worker gets data later. Find its caller and every output branch before changing it.

[Course index](../00_START_HERE.md)
