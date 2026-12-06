#include <atomic>
#include <chrono>
#include <cmath>
#include <csignal>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>

#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/channel/channel_subscriber.hpp>
#include <booster/idl/b1/LowState.h>

namespace {

using booster::robot::ChannelFactory;
using booster::robot::ChannelSubscriber;
using booster_interface::msg::LowState;

constexpr const char* kTopic =
    "rt/low_state";

std::atomic<bool> g_running{true};

std::atomic<uint64_t> g_count{0};

std::mutex g_mutex;

bool g_have_sample = false;

double g_rpy[3] =
{
    0.0, 0.0, 0.0
};

double g_gyro[3] =
{
    0.0, 0.0, 0.0
};

double g_acc[3] =
{
    0.0, 0.0, 0.0
};

double norm3(
    const double v[3])
{
    return std::sqrt(
        v[0] * v[0] +
        v[1] * v[1] +
        v[2] * v[2]);
}

bool finite3(
    const double v[3])
{
    return
        std::isfinite(v[0]) &&
        std::isfinite(v[1]) &&
        std::isfinite(v[2]);
}

void SignalHandler(int)
{
    g_running = false;
}

void Handler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* low_state =
        static_cast<const LowState*>(
            msg);

    const auto& imu =
        low_state->imu_state();

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        g_rpy[0] =
            imu.rpy()[0];

        g_rpy[1] =
            imu.rpy()[1];

        g_rpy[2] =
            imu.rpy()[2];

        g_gyro[0] =
            imu.gyro()[0];

        g_gyro[1] =
            imu.gyro()[1];

        g_gyro[2] =
            imu.gyro()[2];

        g_acc[0] =
            imu.acc()[0];

        g_acc[1] =
            imu.acc()[1];

        g_acc[2] =
            imu.acc()[2];

        g_have_sample = true;
    }

    ++g_count;
}

void PrintUsage(
    const char* executable)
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

int main(
    int argc,
    char** argv)
{
    if (argc < 2)
    {
        PrintUsage(argv[0]);

        return 1;
    }

    std::signal(
        SIGINT,
        SignalHandler);

    std::signal(
        SIGTERM,
        SignalHandler);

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
            << "[FAIL] empty network interface"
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
        << " BOOSTER T2 REAL IMU PROBE\n"
        << " READ ONLY\n"
        << "============================================================\n"
        << "topic="
        << kTopic
        << "\n"
        << "network_interface="
        << network_interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "duration_seconds="
        << duration_seconds
        << "\n"
        << "publishers_created=0\n"
        << "LowCmd_sent=false\n"
        << "============================================================"
        << std::endl;

    ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

    ChannelSubscriber<LowState> subscriber(
        kTopic,
        Handler);

    subscriber.InitChannel();

    std::this_thread::sleep_for(
        std::chrono::seconds(1));

    const auto matched =
        subscriber.GetMatchedPublicationsCount();

    std::cout
        << "matched_writers="
        << matched
        << std::endl;

    const auto start =
        std::chrono::steady_clock::now();

    std::cout
        << "Collecting IMU data..."
        << std::endl;

    while (g_running)
    {
        const auto now =
            std::chrono::steady_clock::now();

        const double elapsed =
            std::chrono::duration<double>(
                now - start).count();

        if (
            elapsed >=
            static_cast<double>(
                duration_seconds))
        {
            break;
        }

        std::this_thread::sleep_for(
            std::chrono::milliseconds(100));
    }

    const auto end =
        std::chrono::steady_clock::now();

    const double elapsed =
        std::chrono::duration<double>(
            end - start).count();

    const uint64_t count =
        g_count.load();

    const double rate =
        elapsed > 0.0
            ? static_cast<double>(
                  count) /
                  elapsed
            : 0.0;

    std::cout
        << std::fixed
        << std::setprecision(6);

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " IMU RESULT"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "interrupted="
        << (!g_running)
        << std::endl;

    std::cout
        << "message_count="
        << count
        << std::endl;

    std::cout
        << "rate_hz="
        << rate
        << std::endl;

    std::cout
        << "message_received="
        << g_have_sample
        << std::endl;

    bool finite = false;

    double gyro_norm = 0.0;

    double acc_norm = 0.0;

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        if (g_have_sample)
        {
            std::cout
                << "rpy="
                << g_rpy[0]
                << ","
                << g_rpy[1]
                << ","
                << g_rpy[2]
                << std::endl;

            std::cout
                << "gyro="
                << g_gyro[0]
                << ","
                << g_gyro[1]
                << ","
                << g_gyro[2]
                << std::endl;

            std::cout
                << "acc="
                << g_acc[0]
                << ","
                << g_acc[1]
                << ","
                << g_acc[2]
                << std::endl;

            finite =
                finite3(g_rpy) &&
                finite3(g_gyro) &&
                finite3(g_acc);

            gyro_norm =
                norm3(g_gyro);

            acc_norm =
                norm3(g_acc);

            std::cout
                << "finite="
                << finite
                << std::endl;

            std::cout
                << "gyro_norm="
                << gyro_norm
                << std::endl;

            std::cout
                << "acceleration_norm="
                << acc_norm
                << std::endl;
        }
    }

    std::cout
        << "publishers_created=0"
        << std::endl;

    std::cout
        << "LowCmd_sent=false"
        << std::endl;

    subscriber.CloseChannel();

    if (
        matched == 0 &&
        count == 0)
    {
        std::cerr
            << "[FAIL] No Booster LowState writer detected"
            << std::endl;

        return 2;
    }

    if (count == 0)
    {
        std::cerr
            << "[FAIL] No IMU samples received"
            << std::endl;

        return 3;
    }

    if (!finite)
    {
        std::cerr
            << "[FAIL] IMU contains non-finite data"
            << std::endl;

        return 4;
    }

    std::cout
        << "[PASS] LowState writer detected"
        << std::endl;

    std::cout
        << "[PASS] IMU samples received"
        << std::endl;

    std::cout
        << "[PASS] IMU rate measured"
        << std::endl;

    std::cout
        << "[PASS] RPY readable"
        << std::endl;

    std::cout
        << "[PASS] gyro readable"
        << std::endl;

    std::cout
        << "[PASS] acceleration readable"
        << std::endl;

    std::cout
        << "[PASS] finite-value validation"
        << std::endl;

    std::cout
        << "[PASS] Section 09 real IMU probe"
        << std::endl;

    return 0;
}
