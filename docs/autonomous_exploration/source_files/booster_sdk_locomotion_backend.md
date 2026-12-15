# Native transport and SDK calls

[Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp](../../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp)

Read each range as existing source. Code excerpts retain worktree line numbering. The table above each excerpt names the responsibility; live ordering depends on the executor and active profile.

## Lines 17–43

Configure channel and client initialization.

```cpp
  17  )
  18  {
  19      if(network_interface.empty())
  20      {
  21          reason =
  22              "SDK network interface is empty";
  23  
  24          return false;
  25      }
  26  
  27      booster::robot::ChannelFactory::Instance()->Init(
  28          domain_id,
  29          network_interface
  30      );
  31  
  32      client_.Init();
  33  
  34      // Transport initialization must work before the robot is online.
  35      // Each RPC reports its own timeout/failure; discovery at startup must not
  36      // permanently disable commands when the robot later returns.
  37      initialized_ = true;
  38      walking_mode_ready_ = false;
  39      reason = "B1LocoClient transport initialized (robot availability checked by RPC)";
  40  
  41      return true;
  42  }
  43  
```

## Lines 120–154

Convert velocities and invoke MoveCommand.

```cpp
 120  
 121      if(!Ready())
 122      {
 123          reason =
 124              "SDK locomotion backend not ready";
 125  
 126          return false;
 127      }
 128  
 129      if(!EnsureWalkingMode(reason))
 130      {
 131          return false;
 132      }
 133  
 134      const int32_t rc =
 135          client_.MoveCommand(
 136              static_cast<float>(vx),
 137              static_cast<float>(vy),
 138              static_cast<float>(vyaw)
 139          );
 140  
 141      if(rc != 0)
 142      {
 143          std::ostringstream stream;
 144  
 145          stream
 146              << "MoveCommand failed, rc="
 147              << rc;
 148  
 149          reason = stream.str();
 150  
 151          return false;
 152      }
 153  
 154      std::ostringstream stream;
```

## Lines 185–218

Submit native stop and inspect its return code.

```cpp
 185       * Do not use:
 186       *   LowCmd
 187       *   joint control
 188       *   custom gait control
 189       *
 190       * The existing Booster T2 project uses Move(0,0,0)
 191       * as its high-level stop path.
 192       */
 193      const int32_t rc =
 194          client_.Move(
 195              0.0F,
 196              0.0F,
 197              0.0F
 198          );
 199  
 200      if(rc != 0)
 201      {
 202          std::ostringstream stream;
 203  
 204          stream
 205              << "Move(0,0,0) stop failed, rc="
 206              << rc;
 207  
 208          reason = stream.str();
 209  
 210          return false;
 211      }
 212  
 213      reason =
 214          "high-level zero-velocity stop submitted";
 215  
 216      return true;
 217  }
 218  
```

[File and function connections](../05_FILE_AND_FUNCTION_CONNECTIONS.md) · [Endpoint reference](../06_ROS2_TOPICS_SERVICES_ACTIONS.md)
