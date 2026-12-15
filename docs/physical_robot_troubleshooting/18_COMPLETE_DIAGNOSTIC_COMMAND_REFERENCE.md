# Complete diagnostic command reference

Commands are for future inspection in the named terminal. The audit used local reads, not robot probes, install commands, or movement requests. Replace example paths and topic names with measured values. ROS CLI commands can participate in DDS discovery, so only run them within the approved passive network scope.

| Terminal | Command | Inspect and interpret |
| --- | --- | --- |
| Windows PowerShell | `wsl --status`, `Get-NetAdapter`, `Get-NetIPConfiguration` | WSL and Ethernet baseline; compare Windows and Linux address views |
| Linux terminal | `uname -m`, `dpkg --print-architecture`, `cat /etc/os-release` | Distinguish AMD64 development and ARM64 target; confirm the release before selecting artifacts |
| Target image | `python3 --version`, `python3 -m pip debug --verbose`, `python3 -m pip check` | Python ABI tags and installed dependency consistency |
| Staging | `dpkg-deb -f /path/to/package.deb Package Version Architecture Depends`, `sha256sum -c /path/to/bundle.sha256` | Identify deb metadata and validate staged bytes, independently of install success |
| Staging or target | `file /path/to/native/executable`, `readelf -h /path/to/native/executable`, `readelf -d /path/to/native/executable` | ELF architecture and library names; compare with the approved target runtime |
| Physical network observer | `ip -br link`, `ip -br address`, `ip route get ROBOT_IP`, `ss -lunp` | Link, source address, chosen route and owned UDP sockets |
| Sourced ROS terminal | `printenv ROS_DOMAIN_ID RMW_IMPLEMENTATION ROS_AUTOMATIC_DISCOVERY_RANGE BOOSTER_SDK_DOMAIN BOOSTER_IFACE` | Compare discovery and native SDK selectors; an empty variable can mean the process default |
| Sourced ROS terminal | `ros2 pkg prefix booster_t2_slam`, `ros2 pkg executables booster_t2_slam` | Installed prefix and entry points; stale overlay is distinct from a source defect |
| Sourced ROS terminal | `ros2 launch booster_t2_bringup full_system.launch.py --show-args` | Show declared launch arguments without starting the node graph |
| Sourced ROS observer | `ros2 node list`, `ros2 node info /rtabmap/rtabmap` | Compare discovered nodes and registered endpoints; stale nodes may still be listed briefly |
| Sourced ROS observer | `ros2 topic list -t`, `ros2 topic info -v TOPIC`, `ros2 interface show TYPE` | Type, authority, endpoints and QoS; discovery does not prove delivery |
| Sourced ROS observer | `timeout 8s ros2 topic hz TOPIC`, `timeout 8s ros2 topic echo --once TOPIC --field header` | Observe measured rate and source timestamp; use compatible QoS including transient-local where confirmed |
| Sourced ROS observer | `ros2 param list NODE`, `ros2 param get NODE PARAMETER` | Inspect effective parameter values without changing them |
| Sourced ROS observer | `ros2 service list -t`, `ros2 action list -t` | Discover contracts; do not call motion services or send action goals in passive commissioning |
| Sourced ROS observer | `timeout 8s ros2 run tf2_ros tf2_echo map base_footprint` | Inspect the chain at runtime and record missing frame or timing errors |
| Local host | `ss -ltnp`, `curl -fsS http://127.0.0.1:8000/api/health` | Identify local ownership and verify dashboard runtime state |
| Target passive stage | `free -h`, `df -h`, `df -i`, `ps -eo pid,comm,%cpu,%mem --sort=-%cpu` | Record memory, space, inode and process-pressure baseline |
| Archived copy | `stat /path/to/map.db`, `sqlite3 -readonly /path/to/map.db 'PRAGMA quick_check;'` | Verify database metadata and check integrity on a preserved copy |

Installing software, changing configuration, restarting a controller, starting a native SDK probe on a connected robot, sending messages, changing firmware and running motion tests are separate operations and were not performed. The repository [inspection script](../../Booster_T2/tools/inspect_booster_t2_interfaces.sh) first inspects network configuration and can sample specified topics under approved passive conditions.
