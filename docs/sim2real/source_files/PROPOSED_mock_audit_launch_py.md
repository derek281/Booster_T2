# mock_audit.launch.py

**Proposed example**

Path: proposed/mock_audit.launch.py

[Full proposal and design notes](../21_LAUNCH_AND_CONFIGURATION_GUIDE.md)

## Original lines

```python
   1  from pathlib import Path
   2  
   3  from ament_index_python.packages import get_package_share_directory
   4  from launch import LaunchDescription
   5  from launch_ros.actions import Node
   6  
   7  
   8  def generate_launch_description():
   9      config = Path(get_package_share_directory("booster_t2_sim2real")) / "config" / "mock_audit.yaml"
  10      return LaunchDescription([
  11          Node(package="booster_t2_sim2real", executable="mock_audit",
  12               name="sim2real_mock_audit", parameters=[str(config)], output="screen"),
  13      ])
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | from pathlib import Path | Import | Loads the module and binds names via from pathlib import Path | — | Module dependency | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | from ament_index_python.packages import get_package_share_directory | Import | Loads the module and binds names via from ament_index_python.packages import get_package_share_directory | — | Module dependency | Module / file scope |
| 4 | from launch import LaunchDescription | Import | Loads the module and binds names via from launch import LaunchDescription | — | Module dependency | Module / file scope |
| 5 | from launch_ros.actions import Node | Import | Loads the module and binds names via from launch_ros.actions import Node | — | Module dependency | Module / file scope |
| 6 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 7 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 8 | def generate_launch_description(): | Function declaration | Defines generate_launch_description(); body runs on invocation | — | Caller or registered executor callback | generate_launch_description |
| 9 |     config = Path(get_package_share_directory("booster_t2_sim2real")) / "config" / "mock_audit.yaml" | Assignment | Updates config using Path(get_package_share_directory('booster_t2_sim2real')) / 'config' / 'mock_audit.yaml' | — | Path, get_package_share_directory | generate_launch_description |
| 10 |     return LaunchDescription([ | Return | Exits with LaunchDescription([Node(package='booster_t2_sim2real', executable='mock_audit', name='sim2real_mock_audit', parameters=[str(config)], output='screen')]) | — | Calling function or service transport | generate_launch_description |
| 11 |         Node(package="booster_t2_sim2real", executable="mock_audit", | API call | Invokes Node with the configured arguments | — | Node | generate_launch_description |
| 12 |              name="sim2real_mock_audit", parameters=[str(config)], output="screen"), | API call | Invokes str with config | — | str | generate_launch_description |
| 13 |     ]) | Statement or continuation | Contributes ]) to the enclosing expression or block | — | Adjacent lines | generate_launch_description |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| generate_launch_description | 8 |  | LaunchDescription, Path, Node, get_package_share_directory, str |
