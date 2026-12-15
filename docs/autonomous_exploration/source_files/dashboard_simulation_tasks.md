# Virtual status and goal socket

[Booster_T2/tools/dashboard_simulation_tasks.py](../../../Booster_T2/tools/dashboard_simulation_tasks.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 256–265

def navigation_command

```python
 256      def navigation_command(self, payload, *, start_allowed):
 257          try:
 258              command = json.loads(payload)
 259              if command["session"] != self.navigation_session or not self.explorer.goals_enabled:
 260                  return
 261              action = command["action"]
 262              self.navigation_request = command["request_id"]
 263              self.navigation_error = None
 264              if action == "start":
 265                  if not start_allowed:
```

## Lines 335–344

def update_status

```python
 335      def update_status(self, contact, *, manual=False):
 336          now = time.monotonic()
 337          if now >= self.next_update:
 338              self.next_update = now + 1.
 339              grid = self.explorer.map
 340              if grid is not None and grid is not self.last_map:
 341                  self.last_map = grid
 342                  cells = np.asarray(grid.data)
 343                  if grid.header.frame_id == "map" and (grid.info.origin.orientation.z == 0
 344                                                         and grid.info.origin.orientation.x == 0
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
