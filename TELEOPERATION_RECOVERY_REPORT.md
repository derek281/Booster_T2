# Booster T2 Teleoperation recovery

## Git history and root cause

- Original console commit: `7b8916da1cc85063c18d97ad46fdd67816da08e2` (`ui: console-style Teleop page and top-bar tab navigation`).
- The console moved into `Booster_T2/dashboard` in `b658ed9`. The page at the current baseline, `9531dbfa321cda61dcca50415b200fbc4157ebdb`, has the same Git blob as the page in the original console commit.
- The reset came from the uncommitted `TeleopPage.tsx` changes on top of that baseline. The simulation and physical fallback branches selected reduced views in place of the console. There is no regression commit for this replacement. Commit `9531dbf` introduced the separate Gazebo controls and added an optional camera toolbar setting whose default retained the original toolbar.
- The investigation covered local and remote-tracking branches, tags, reflog, stashes, and path history across the directory move. The stash list was empty.

## Recovered console and integration

The existing `dashboard/frontend/src/pages/TeleopPage.tsx` again renders the historical console for Booster T2 when health data is available. The console uses the original widgets from `src/components/teleop/` and the original grid and visual rules in `src/styles/teleop.css`. It includes the primary and additional cameras, keyboard pad and on-screen hold buttons, deadman, execute request, STOP, current and reported velocity, presets, limits, robot status, command-path status and shortcut help. The recovered revision had no dedicated virtual joystick or posture selector in this tab. Posture and motion selection live in the Motions tab.

The original `src/hooks/useKeyboardTeleop.ts`, `src/utils/keyboardTeleop.ts`, robot health checks and `src/services/apiClient.ts` still connect keyboard and on-screen controls to the existing robot-scoped REST interface. When the backend reports no Booster teleop path, the historical controls remain visible and disabled. In an explicit Gazebo profile the console remains visible and the existing Gazebo drive panel supplies automation and manual hold controls. That panel uses the simulation motion API and a local Unix socket. The historical ROS keyboard controls do not issue Gazebo commands. The simulation ROS profile has no physical teleoperation publisher.

Files changed for this recovery:

- `Booster_T2/dashboard/frontend/src/pages/TeleopPage.tsx` restores the historical render path and keeps the Gazebo controls alongside it.
- `Booster_T2/dashboard/frontend/src/pages/TeleopPage.test.tsx` adds coverage for the original controls in the monitoring profile.
- `TELEOPERATION_RECOVERY_REPORT.md` records the recovery and rollback steps.

## Backend, ROS 2 and dependencies

`dashboard/backend/app/api/robot_scoped.py` handles `GET /api/robots/{robot_id}/teleop/status` and POST requests under the same prefix for `deadman`, `execute-request`, `cmd-vel` and `stop`. `app/api/teleop.py` retains the legacy aliases. `app/robots/booster_t2/ros/teleop_bridge.py` uses the topic configuration in `app/config/settings.py`. The ROS bridge package contains `launch/booster_t2_teleop.launch.py`, `src/booster_t2_teleop_node.cpp` and the existing SDK integration.

| ROS 2 topic | Message type | Purpose |
| --- | --- | --- |
| `/booster_t2/teleop/cmd_vel` | `geometry_msgs/msg/Twist` | Velocity request |
| `/booster_t2/teleop/deadman` | `std_msgs/msg/Bool` | Deadman heartbeat and release |
| `/booster_t2/teleop/execute_enable` | `std_msgs/msg/Bool` | Execute request |
| `/booster_t2/teleop/status` | `std_msgs/msg/String` | Teleop status and command feedback |

STOP uses the REST stop endpoint and the existing bridge stop sequence. The original teleop path uses topics for motion and status, with no dedicated ROS action for the console. The velocity limits, deadman lease, watchdog, robot selection and guarded physical execution remain backend and bridge responsibilities.

Frontend dependencies are pinned by `dashboard/frontend/package-lock.json`. The backend uses FastAPI, Pydantic and Uvicorn from `dashboard/backend/requirements.txt`. ROS mode additionally needs ROS 2 Kilted with `rclpy`, `geometry_msgs`, `std_msgs` and the built Booster bridge. Commissioned physical control uses the existing Booster C++ SDK configuration. No package, topic or dependency changes were required.

## Validation

- Type checking, production build and all 428 frontend tests passed. The suite covers keyboard handling, identity checks, monitoring, camera feedback and other dashboard tabs.
- ROS 2 Kilted built `booster_interface` and `booster_t2_ros_bridge`. An isolated localhost dry-run launch advertised all four interfaces above with SDK and physical execution disabled.
- A loopback dashboard startup smoke test served `/teleop` and returned healthy REST responses. Running the existing virtual walking controller against its real Unix socket confirmed manual selection, forward velocity and STOP. An offline robot-state fixture supplied the simulator status for this test.
- The focused backend suite found existing failures in the robot-scoped route architecture check and in the offline and stale safety status expectations. The full backend run also reported failures and reached its 65-second limit at about 49% of the suite. The recovery changes only frontend code and this report.
- Full Gazebo movement remains unverified in this environment because the Gazebo `gz` executable was unavailable. Live camera display, guarded SDK execution, watchdog behavior on the connected Booster and physical STOP remain hardware-dependent. The automatic tests issued no physical robot motion commands.

## Launch and use

Run from the repository root. For live Gazebo telemetry and controls, use a shared ROS domain and the walk launcher.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=150 GZ_PARTITION=t2_dashboard_walk \
  bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

Start the dashboard in a second terminal with the same ROS domain.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=150 DASHBOARD_PORT=8002 \
  bash Booster_T2/dashboard/scripts/start_dashboard.sh --simulation-ros
```

Open `http://127.0.0.1:8002/teleop`. For manual Gazebo movement, disable **Automation** in **Gazebo drive**, then hold a direction and release to stop. The console’s camera and status areas display feeds that the selected dashboard profile supplies.

For the original keyboard console in a standalone software demonstration:

```bash
DASHBOARD_PORT=8002 bash Booster_T2/dashboard/scripts/start_dashboard.sh --demo
```

For a connected Booster, start with the `--ros` monitoring profile. Follow the [physical bring-up guide](Booster_T2/docs/physical_t2.md) before using the separately commissioned bridge and the `--ros-control` dashboard profile. The original console uses **Z** for the deadman, **W/A/S/D** for motion, **Q/E** for rotation, **X** for the execute request, and **Space** or **Esc** for STOP.

## Backup and rollback

The branch `backup/teleoperation-before-recovery` points to the starting commit. The tracked changes and untracked simulation test present before recovery were saved in `/tmp/booster-t2-teleop-pre-recovery.patch` and `/tmp/booster-t2-teleop-pre-recovery-untracked.tar`. A Git bundle of the backup branch is at `/tmp/booster-t2-teleop-before-recovery.bundle`.

To undo just the recovery after committing it, use `git revert <recovery-commit>`. To recover the exact pre-recovery uncommitted Teleop page on top of that original baseline, check and apply just that path from the saved patch:

```bash
path=Booster_T2/dashboard/frontend/src/pages/TeleopPage.tsx
git apply --check --include="$path" /tmp/booster-t2-teleop-pre-recovery.patch
git apply --include="$path" /tmp/booster-t2-teleop-pre-recovery.patch
```
