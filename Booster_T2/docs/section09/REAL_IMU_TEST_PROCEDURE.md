# Section 09 Real T2 IMU Test Procedure

## 1. Find the Booster-facing interface

Run:

    ip -br link
    ip -br addr
    ip route

Do not assume WSL eth0 is connected to Booster.

## 2. Start the IMU probe

    cd ~/robot_project/booster_t2/build

    ./booster_real_imu_probe <interface> 0 10

Example only:

    ./booster_real_imu_probe eth0 0 10

## 3. Confirm DDS match

Expected:

    matched_writers > 0

## 4. Confirm traffic

Expected:

    message_count > 0
    rate_hz > 0
    message_received=1

Record the actual rate.

## 5. Stationary test

Place robot safely stationary.

Record:

    rpy
    gyro
    acc
    gyro_norm
    acceleration_norm

The gyro should normally be relatively small while stationary.

Acceleration should reflect gravity according to actual IMU orientation.

Do not assume which axis contains +g or -g until validated on the robot.

## 6. Roll test

With the robot in a safe condition, carefully change roll orientation.

Confirm the relevant RPY value changes consistently.

Do not command locomotion for this test.

## 7. Pitch test

Carefully change pitch orientation.

Confirm the relevant RPY value changes consistently.

## 8. Yaw test

Rotate the robot/platform safely about vertical axis if practical.

Confirm yaw changes consistently.

## 9. Gyroscope test

Rotate the IMU/robot slowly.

Confirm gyro values respond during motion and return near their stationary values.

## 10. Acceleration test

Carefully move the robot or sensor.

Confirm acceleration values respond.

No exact threshold is assumed before physical characterization.

## 11. Ctrl+C test

Run:

    ./booster_real_imu_probe <interface> 0 60

Press Ctrl+C.

Expected:

    interrupted=1

followed by the final result summary and clean exit.

## 12. Rate characterization

Record:

    rate_hz

Then derive an appropriate stale threshold.

Concept:

    period = 1 / rate_hz

Choose a stale threshold several expected message periods long.

The current 1-second development threshold is temporary.

