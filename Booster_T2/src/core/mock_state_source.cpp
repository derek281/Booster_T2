#include "booster_t2/mock_state_source.hpp"

namespace booster_t2 {

MockStateSource::MockStateSource(
    StateStore& store)
    : store_(store)
{
}

void MockStateSource::publishTestState()
{
    store_.setConnected(true);

    store_.setMode("MOCK");

    store_.setStatus("READY");

    ImuState imu;

    imu.roll = 0.01;
    imu.pitch = -0.02;
    imu.yaw = 0.10;

    imu.angular_velocity_x = 0.1;
    imu.angular_velocity_y = 0.2;
    imu.angular_velocity_z = 0.3;

    imu.linear_acceleration_x = 0.0;
    imu.linear_acceleration_y = 0.0;
    imu.linear_acceleration_z = 9.81;

    imu.timestamp_ns = 1000000000ULL;

    imu.valid = true;

    store_.updateImu(imu);

    BatteryState battery;

    battery.percentage = 85.0;
    battery.voltage = 48.0;
    battery.current = 2.5;

    battery.timestamp_ns = 1000000000ULL;

    battery.valid = true;

    store_.updateBattery(battery);

    OdomState odom;

    odom.x = 1.0;
    odom.y = 2.0;
    odom.z = 0.0;

    odom.yaw = 0.5;

    odom.vx = 0.2;
    odom.vy = 0.0;
    odom.vyaw = 0.1;

    odom.timestamp_ns = 1000000000ULL;

    odom.valid = true;

    store_.updateOdometry(odom);

    FallState fall;

    fall.fallen = false;
    fall.state = "STANDING";

    fall.timestamp_ns = 1000000000ULL;

    fall.valid = true;

    store_.updateFallState(fall);

    RemoteControllerState remote;

    remote.left_x = 0.0;
    remote.left_y = 0.5;

    remote.right_x = 0.1;
    remote.right_y = 0.0;

    remote.button_a = true;

    remote.timestamp_ns = 1000000000ULL;

    remote.valid = true;

    store_.updateRemoteController(remote);

    std::vector<JointState> joints;

    for (int i = 0; i < 31; ++i)
    {
        JointState joint;

        joint.name =
            "joint_" + std::to_string(i);

        joint.position =
            static_cast<double>(i) * 0.01;

        joint.velocity = 0.0;
        joint.effort = 0.0;

        joint.temperature = 35.0;

        joint.valid = true;

        joints.push_back(joint);
    }

    store_.updateJoints(
        joints,
        1000000000ULL);
}

}  // namespace booster_t2
