# Operator input UI

[Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 9–24

ROS Bool publishers and local UI state.

```python
   9  def main():
  10      with rclpy.init():
  11          node = rclpy.create_node("autonomy_permit")
  12          topics = ("/booster_t2/teleop/deadman", "/booster_t2/teleop/execute_enable",
  13                    "/booster_t2/autonomy/permit")
  14          publishers = [node.create_publisher(Bool, topic, 1) for topic in topics]
  15          window = tk.Tk()
  16          window.title("Booster T2 autonomy permit")
  17          button = tk.Button(window, text="Hold to permit autonomous motion", padx=24, pady=18)
  18          button.pack()
  19          held = False
  20  
  21          def publish(value):
  22              for publisher in publishers:
  23                  publisher.publish(Bool(data=value))
  24  
```

## Lines 25–53

Button press, heartbeat, release and shutdown callbacks.

```python
  25          def stop(_event=None):
  26              nonlocal held
  27              held = False
  28              publish(False)
  29  
  30          def press(_event):
  31              nonlocal held
  32              held = True
  33              publish(True)
  34  
  35          def tick():
  36              if not rclpy.ok():
  37                  window.quit()
  38                  return
  39              if held:
  40                  publish(True)
  41              window.after(100, tick)
  42  
  43          button.bind("<ButtonPress-1>", press)
  44          window.bind("<ButtonRelease-1>", stop)
  45          button.bind("<Leave>", stop)
  46          window.bind("<FocusOut>", stop)
  47          window.bind("<Escape>", stop)
  48          window.after(100, tick)
  49          try:
  50              window.mainloop()
  51          finally:
  52              if rclpy.ok():
  53                  stop()
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
