# motion_file.py

**Current workspace source**

Path: Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py

[Open source](../../../Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py)

## Original lines

```python
   1  """Validate and store observed joint motion without authorizing execution."""
   2  
   3  import json
   4  import math
   5  from pathlib import Path
   6  import re
   7  from tempfile import NamedTemporaryFile
   8  
   9  
  10  def validate(motion, expected_joints=None):
  11      if motion["schema"] != 1 or motion["model"] != "Booster T2" or motion["type"] != "observed_joint_states":
  12          raise ValueError("Unsupported robot model or motion type")
  13      names = motion["joints"]
  14      if (not isinstance(names, list) or not names
  15              or not all(isinstance(name, str) and name for name in names) or len(set(names)) != len(names)):
  16          raise ValueError("Invalid joint names")
  17      if expected_joints is not None and names != list(expected_joints):
  18          raise ValueError("Joint names or ordering differ from current feedback")
  19      previous = -1
  20      if not motion["samples"]:
  21          raise ValueError("Motion has no samples")
  22      for sample in motion["samples"]:
  23          stamp = sample["time_ns"]
  24          if type(stamp) is not int or stamp <= previous:
  25              raise ValueError("Motion timestamps must strictly increase")
  26          previous = stamp
  27          for field in ("positions", "velocities"):
  28              values = sample[field]
  29              if field == "velocities" and not values:
  30                  continue
  31              if len(values) != len(names) or not all(type(v) in (int, float) and math.isfinite(v) for v in values):
  32                  raise ValueError(f"Invalid joint {field}")
  33      return motion
  34  
  35  
  36  def save(directory, name, motion):
  37      validate(motion)
  38      if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name):
  39          raise ValueError("Use a simple motion name")
  40      directory = Path(directory)
  41      directory.mkdir(parents=True, exist_ok=True)
  42      with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output:
  43          temporary = Path(output.name)
  44          try:
  45              json.dump(motion, output, allow_nan=False)
  46              output.close()
  47              destination = directory / f"{name}.json"
  48              temporary.replace(destination)
  49          finally:
  50              temporary.unlink(missing_ok=True)
  51      return destination
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | """Validate and store observed joint motion without authorizing execution.""" | Statement or continuation | Contributes """Validate and store observed joint motion without authorizing execution.""" to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | import json | Import | Loads the module and binds names via import json | — | Module dependency | Module / file scope |
| 4 | import math | Import | Loads the module and binds names via import math | — | Module dependency | Module / file scope |
| 5 | from pathlib import Path | Import | Loads the module and binds names via from pathlib import Path | — | Module dependency | Module / file scope |
| 6 | import re | Import | Loads the module and binds names via import re | — | Module dependency | Module / file scope |
| 7 | from tempfile import NamedTemporaryFile | Import | Loads the module and binds names via from tempfile import NamedTemporaryFile | — | Module dependency | Module / file scope |
| 8 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 9 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 10 | def validate(motion, expected_joints=None): | Function declaration | Defines validate(motion, expected_joints=None); body runs on invocation | — | Caller or registered executor callback | validate |
| 11 |     if motion["schema"] != 1 or motion["model"] != "Booster T2" or motion["type"] != "observed_joint_states": | Condition or loop | Evaluates motion['schema'] != 1 or motion['model'] != 'Booster T2' or motion['type'] != 'observed_joint_states' before executing the block | Predicate / bound test | Guarded body | validate |
| 12 |         raise ValueError("Unsupported robot model or motion type") | Statement or continuation | Contributes raise ValueError("Unsupported robot model or motion type") to the enclosing expression or block | — | Adjacent lines | validate |
| 13 |     names = motion["joints"] | Assignment | Updates names using motion['joints'] | — | Enclosing state | validate |
| 14 |     if (not isinstance(names, list) or not names | Condition or loop | Evaluates not isinstance(names, list) or not names or (not all((isinstance(name, str) and name for name in names))) or (len(set(names)) != len(names)) before executing the block | Predicate / bound test | Guarded body | validate |
| 15 |             or not all(isinstance(name, str) and name for name in names) or len(set(names)) != len(names)): | API call | Invokes all with (isinstance(name, str) and name for name in names) | — | all | validate |
| 16 |         raise ValueError("Invalid joint names") | Statement or continuation | Contributes raise ValueError("Invalid joint names") to the enclosing expression or block | — | Adjacent lines | validate |
| 17 |     if expected_joints is not None and names != list(expected_joints): | Condition or loop | Evaluates expected_joints is not None and names != list(expected_joints) before executing the block | Predicate / bound test | Guarded body | validate |
| 18 |         raise ValueError("Joint names or ordering differ from current feedback") | Statement or continuation | Contributes raise ValueError("Joint names or ordering differ from current feedback") to the enclosing expression or block | — | Adjacent lines | validate |
| 19 |     previous = -1 | Assignment | Updates previous using -1 | — | Enclosing state | validate |
| 20 |     if not motion["samples"]: | Condition or loop | Evaluates not motion['samples'] before executing the block | Predicate / bound test | Guarded body | validate |
| 21 |         raise ValueError("Motion has no samples") | Statement or continuation | Contributes raise ValueError("Motion has no samples") to the enclosing expression or block | — | Adjacent lines | validate |
| 22 |     for sample in motion["samples"]: | Iteration | Binds sample from motion['samples'] | Ordered iteration | Loop body | validate |
| 23 |         stamp = sample["time_ns"] | Assignment | Updates stamp using sample['time_ns'] | Record source or arrival time according to the named clock | Enclosing state | validate |
| 24 |         if type(stamp) is not int or stamp &lt;= previous: | Condition or loop | Evaluates type(stamp) is not int or stamp &lt;= previous before executing the block | Predicate / bound test | Guarded body | validate |
| 25 |             raise ValueError("Motion timestamps must strictly increase") | Statement or continuation | Contributes raise ValueError("Motion timestamps must strictly increase") to the enclosing expression or block | — | Adjacent lines | validate |
| 26 |         previous = stamp | Assignment | Updates previous using stamp | — | Enclosing state | validate |
| 27 |         for field in ("positions", "velocities"): | Iteration | Binds field from ('positions', 'velocities') | Ordered iteration | Loop body | validate |
| 28 |             values = sample[field] | Assignment | Updates values using sample[field] | — | Enclosing state | validate |
| 29 |             if field == "velocities" and not values: | Condition or loop | Evaluates field == 'velocities' and (not values) before executing the block | Predicate / bound test | Guarded body | validate |
| 30 |                 continue | Statement or continuation | Contributes continue to the enclosing expression or block | — | Adjacent lines | validate |
| 31 |             if len(values) != len(names) or not all(type(v) in (int, float) and math.isfinite(v) for v in values): | Condition or loop | Evaluates len(values) != len(names) or not all((type(v) in (int, float) and math.isfinite(v) for v in values)) before executing the block | Predicate / bound test | Guarded body | validate |
| 32 |                 raise ValueError(f"Invalid joint {field}") | Statement or continuation | Contributes raise ValueError(f"Invalid joint {field}") to the enclosing expression or block | — | Adjacent lines | validate |
| 33 |     return motion | Return | Exits with motion | — | Calling function or service transport | validate |
| 34 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 35 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 36 | def save(directory, name, motion): | Function declaration | Defines save(directory, name, motion); body runs on invocation | — | Caller or registered executor callback | save |
| 37 |     validate(motion) | API call | Invokes validate with motion | — | validate | save |
| 38 |     if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name): | Condition or loop | Evaluates not re.fullmatch('[A-Za-z0-9_-]{1,80}', name) before executing the block | Predicate / bound test | Guarded body | save |
| 39 |         raise ValueError("Use a simple motion name") | Statement or continuation | Contributes raise ValueError("Use a simple motion name") to the enclosing expression or block | — | Adjacent lines | save |
| 40 |     directory = Path(directory) | Assignment | Updates directory using Path(directory) | — | Path | save |
| 41 |     directory.mkdir(parents=True, exist_ok=True) | API call | Invokes directory.mkdir with the configured arguments | — | directory.mkdir | save |
| 42 |     with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output: | Statement or continuation | Contributes with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output: to the enclosing expression or block | — | Adjacent lines | save |
| 43 |         temporary = Path(output.name) | Assignment | Updates temporary using Path(output.name) | — | Path | save |
| 44 |         try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | save |
| 45 |             json.dump(motion, output, allow_nan=False) | API call | Invokes json.dump with motion, output | — | json.dump | save |
| 46 |             output.close() | API call | Invokes output.close with the configured arguments | — | output.close | save |
| 47 |             destination = directory / f"{name}.json" | Assignment | Updates destination using directory / f'{name}.json' | — | Enclosing state | save |
| 48 |             temporary.replace(destination) | API call | Invokes temporary.replace with destination | — | temporary.replace | save |
| 49 |         finally: | Statement or continuation | Contributes finally: to the enclosing expression or block | — | Adjacent lines | save |
| 50 |             temporary.unlink(missing_ok=True) | API call | Invokes temporary.unlink with the configured arguments | — | temporary.unlink | save |
| 51 |     return destination | Return | Exits with destination | — | Calling function or service transport | save |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| validate | 10 | motion, expected_joints=None | ValueError, isinstance, all, len, list, set, type, math.isfinite |
| save | 36 | directory, name, motion | validate, Path, directory.mkdir, re.fullmatch, ValueError, NamedTemporaryFile, json.dump, output.close, temporary.replace, temporary.unlink |
