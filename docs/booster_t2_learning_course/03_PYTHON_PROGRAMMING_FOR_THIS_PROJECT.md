# Python through the camera pipeline

A module loads code and exposes names. An installed Python entry point imports the named module and invokes a function. A class groups state and operations. The ROS executor calls methods once messages or timer events are ready. OCR processing has its own handoff from intake to worker.

## Worked example

The expression 2000 / 1000 gives 2 m. A reusable conversion uses a keyword-only scale.

```python
def meters(raw: float, *, scale: float = 1000) -> float:
    return raw / scale
print(meters(2000))
```

| Syntax | Meaning and reading exercise |
|---|---|
| Variable, string, number, bool | A name binds an object. Flags gate behavior, strings name resources, numeric values carry units. |
| List, tuple, dict, set | Lists are ordered and mutable, tuples hold fixed parts, dicts map names, sets test membership. Inspect configuration and gallery handling. |
| Arguments and return | Positional values bind in order, keyword values by name, defaults on definition. Star arguments collect or expand positionals and double-star arguments keywords. |
| Constructor and self | The constructor initializes an instance; inheritance supplies ROS node methods. Overriding selects subclass behavior. |
| Imports and packages | Importing evaluates top-level statements. Running a program can invoke its main function. setup.py maps executable names to callables. |
| Lambda and comprehensions | A lambda makes a small callable; comprehensions build containers. |
| Exceptions and contexts | A try block defines a failure boundary. A with block releases resources at exit through the context manager. |
| Threads and async | A worker can process frames while the executor dispatches input; an async coroutine yields at await points. |
| NumPy and data files | Shape, dtype and strides constrain image conversion. JSON and YAML encode structured data; the virtual environment chooses installed modules. |

## Read the implementation

[ocr_node.py](../../Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py) · lines 216–227 in the inspected worktree.

```python
    def image_callback(self, message):

        # Store only the newest received frame.

        with self.condition:

            if not self.running:
                return

            self.received_frames += 1

            if self.latest_frame is not None:
```

```mermaid
flowchart LR
  N0["ROS subscription"]
  N1["Image callback"]
  N2["Worker handoff"]
  N3["Conversion and inference"]
  N4["Publish or record"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Use `rg -n "def image_callback|def processing_loop|def main" Booster_T2/ros2_ws/src/booster_t2_perception` to find the intake, worker and entry point. Use the reported worker behavior to explain why received frame rate and processed frame rate can differ.
