#include <atomic>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>

#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/channel/channel_subscriber.hpp>

#include <booster/idl/b1/LowState.h>
#include <booster/idl/b1/BatteryState.h>
#include <booster/idl/b1/Odometer.h>

#include <booster/robot/b1/b1_api_const.hpp>

using booster::robot::ChannelFactory;
using booster::robot::ChannelSubscriber;

using booster_interface::msg::LowState;
using booster_interface::msg::BatteryState;
using booster_interface::msg::Odometer;

namespace {

std::atomic<uint64_t> g_low_state_count{0};
std::atomic<uint64_t> g_battery_count{0};
std::atomic<uint64_t> g_odometry_count{0};

std::atomic<bool> g_low_state_valid{false};
std::atomic<bool> g_battery_valid{false};
std::atomic<bool> g_odometry_valid{false};

void LowStateHandler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* state =
        static_cast<const LowState*>(msg);

    ++g_low_state_count;

    /*
     * A received LowState itself is already evidence
     * that the Booster DDS data path is active.
     *
     * We additionally touch the fields used by the
     * official SDK example so type compatibility is
     * validated at compile/runtime.
     */

    const auto serial_count =
        state->motor_state_serial().size();

    const auto parallel_count =
        state->motor_state_parallel().size();

    const auto& imu =
        state->imu_state();

    const auto& rpy =
        imu.rpy();

    const auto& gyro =
        imu.gyro();

    const auto& acc =
        imu.acc();

    (void)serial_count;
    (void)parallel_count;
    (void)rpy;
    (void)gyro;
    (void)acc;

    g_low_state_valid = true;
}

void BatteryHandler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* battery =
        static_cast<const BatteryState*>(msg);

    ++g_battery_count;

    const auto voltage =
        battery->voltage();

    const auto current =
        battery->current();

    const auto soc =
        battery->soc();

    const auto average_voltage =
        battery->average_voltage();

    (void)voltage;
    (void)current;
    (void)soc;
    (void)average_voltage;

    g_battery_valid = true;
}

void OdometerHandler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* odom =
        static_cast<const Odometer*>(msg);

    ++g_odometry_count;

    const auto x =
        odom->x();

    const auto y =
        odom->y();

    const auto theta =
        odom->theta();

    (void)x;
    (void)y;
    (void)theta;

    g_odometry_valid = true;
}

void PrintUsage(const char* executable)
{
    std::cout
        << "Usage:\n"
        << "  "
        << executable
        << " <network_interface> [domain_id] [duration_seconds]\n\n"

        << "Example:\n"
        << "  "
        << executable
        << " eth0 0 10\n";
}

}  // namespace

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        PrintUsage(argv[0]);

        return 1;
    }

    const std::string network_interface =
        argv[1];

    int domain_id = 0;

    if (argc >= 3)
    {
        domain_id =
            std::atoi(argv[2]);
    }

    int duration_seconds = 10;

    if (argc >= 4)
    {
        duration_seconds =
            std::atoi(argv[3]);
    }

    if (network_interface.empty())
    {
        std::cerr
            << "[FAIL] network interface is empty"
            << std::endl;

        return 1;
    }

    if (duration_seconds <= 0)
    {
        std::cerr
            << "[FAIL] duration must be > 0"
            << std::endl;

        return 1;
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL READ-ONLY DDS PROBE\n"
        << "============================================================\n"
        << "network_interface="
        << network_interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "duration_seconds="
        << duration_seconds
        << "\n"
        << "commands_enabled=false\n"
        << "publishers_created=0\n"
        << "============================================================"
        << std::endl;

    /*
     * --------------------------------------------------------
     * 06-08
     * REAL CHANNEL FACTORY INITIALIZATION
     * --------------------------------------------------------
     */

    std::cout
        << "[06-08] Initializing Booster DDS..."
        << std::endl;

    ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

    std::cout
        << "[06-08] ChannelFactory Init() returned"
        << std::endl;

    /*
     * --------------------------------------------------------
     * READ-ONLY SUBSCRIBERS
     * --------------------------------------------------------
     *
     * Exact channels/types come from the installed Booster SDK.
     *
     * No ChannelPublisher is created anywhere in this program.
     */

    ChannelSubscriber<LowState> low_state_subscriber(
        "rt/low_state",
        LowStateHandler);

    ChannelSubscriber<BatteryState> battery_subscriber(
        "rt/battery_state",
        BatteryHandler);

    ChannelSubscriber<Odometer> odometry_subscriber(
        booster::robot::b1::kTopicOdometerState,
        OdometerHandler);

    low_state_subscriber.InitChannel();

    battery_subscriber.InitChannel();

    odometry_subscriber.InitChannel();

    std::cout
        << "[06-09] Subscribers initialized"
        << std::endl;

    /*
     * Give DDS some time to discover matching writers.
     */

    std::this_thread::sleep_for(
        std::chrono::seconds(1));

    const auto low_writers =
        low_state_subscriber.GetMatchedPublicationsCount();

    const auto battery_writers =
        battery_subscriber.GetMatchedPublicationsCount();

    const auto odom_writers =
        odometry_subscriber.GetMatchedPublicationsCount();

    std::cout
        << "matched.low_state="
        << low_writers
        << std::endl;

    std::cout
        << "matched.battery="
        << battery_writers
        << std::endl;

    std::cout
        << "matched.odometry="
        << odom_writers
        << std::endl;

    /*
     * --------------------------------------------------------
     * 06-10
     * DDS DATA VERIFICATION WINDOW
     * --------------------------------------------------------
     */

    std::cout
        << "[06-10] Collecting read-only state..."
        << std::endl;

    const auto start =
        std::chrono::steady_clock::now();

    std::this_thread::sleep_for(
        std::chrono::seconds(
            duration_seconds));

    const auto end =
        std::chrono::steady_clock::now();

    const double elapsed =
        std::chrono::duration<double>(
            end - start).count();

    const auto low_count =
        g_low_state_count.load();

    const auto battery_count =
        g_battery_count.load();

    const auto odom_count =
        g_odometry_count.load();

    const double low_rate =
        elapsed > 0.0
            ? static_cast<double>(low_count) / elapsed
            : 0.0;

    const double battery_rate =
        elapsed > 0.0
            ? static_cast<double>(battery_count) / elapsed
            : 0.0;

    const double odom_rate =
        elapsed > 0.0
            ? static_cast<double>(odom_count) / elapsed
            : 0.0;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "06-10 DDS VERIFICATION"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "low_state.count="
        << low_count
        << std::endl;

    std::cout
        << "low_state.rate_hz="
        << low_rate
        << std::endl;

    std::cout
        << "low_state.valid="
        << g_low_state_valid.load()
        << std::endl;

    std::cout
        << "battery.count="
        << battery_count
        << std::endl;

    std::cout
        << "battery.rate_hz="
        << battery_rate
        << std::endl;

    std::cout
        << "battery.valid="
        << g_battery_valid.load()
        << std::endl;

    std::cout
        << "odometry.count="
        << odom_count
        << std::endl;

    std::cout
        << "odometry.rate_hz="
        << odom_rate
        << std::endl;

    std::cout
        << "odometry.valid="
        << g_odometry_valid.load()
        << std::endl;

    /*
     * --------------------------------------------------------
     * 06-11
     * DISCOVERY ACCEPTANCE
     * --------------------------------------------------------
     */

    const bool any_writer =
        low_writers > 0 ||
        battery_writers > 0 ||
        odom_writers > 0;

    const bool low_received =
        low_count > 0 &&
        g_low_state_valid.load();

    const bool robot_discovered =
        any_writer &&
        low_received;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "06-11 DISCOVERY ACCEPTANCE"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "dds_writer_detected="
        << any_writer
        << std::endl;

    std::cout
        << "low_state_received="
        << low_received
        << std::endl;

    std::cout
        << "robot_discovered="
        << robot_discovered
        << std::endl;

    std::cout
        << "commands_enabled=false"
        << std::endl;

    std::cout
        << "command_publishers=0"
        << std::endl;

    /*
     * Close only readers created by this process.
     */

    low_state_subscriber.CloseChannel();

    battery_subscriber.CloseChannel();

    odometry_subscriber.CloseChannel();

    if (!robot_discovered)
    {
        std::cerr
            << "[FAIL] Booster T2 was not discovered"
            << std::endl;

        return 2;
    }

    std::cout
        << "[PASS] Real Booster DDS communication"
        << std::endl;

    std::cout
        << "[PASS] LowState received"
        << std::endl;

    if (g_battery_valid.load())
    {
        std::cout
            << "[PASS] BatteryState received"
            << std::endl;
    }
    else
    {
        std::cout
            << "[WARN] BatteryState not received"
            << std::endl;
    }

    if (g_odometry_valid.load())
    {
        std::cout
            << "[PASS] Odometer received"
            << std::endl;
    }
    else
    {
        std::cout
            << "[WARN] Odometer not received"
            << std::endl;
    }

    std::cout
        << "[PASS] Section 06 real discovery acceptance"
        << std::endl;

    return 0;
}
