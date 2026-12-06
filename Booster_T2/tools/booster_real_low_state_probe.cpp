#include <atomic>
#include <chrono>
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

constexpr const char* kLowStateTopic =
    "rt/low_state";

std::atomic<bool> g_running{true};

std::atomic<uint64_t> g_count{0};

std::mutex g_data_mutex;

std::size_t g_serial_count = 0;
std::size_t g_parallel_count = 0;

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

double g_first_serial_dq = 0.0;
double g_first_serial_ddq = 0.0;
double g_first_serial_tau = 0.0;

double g_first_parallel_dq = 0.0;
double g_first_parallel_ddq = 0.0;
double g_first_parallel_tau = 0.0;

bool g_have_serial = false;
bool g_have_parallel = false;
bool g_have_message = false;

void SignalHandler(int)
{
    g_running = false;
}

void LowStateHandler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* state =
        static_cast<const LowState*>(msg);

    {
        std::lock_guard<std::mutex> lock(
            g_data_mutex);

        const auto& serial =
            state->motor_state_serial();

        const auto& parallel =
            state->motor_state_parallel();

        const auto& imu =
            state->imu_state();

        g_serial_count =
            serial.size();

        g_parallel_count =
            parallel.size();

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

        g_have_serial =
            !serial.empty();

        if (g_have_serial)
        {
            g_first_serial_dq =
                serial[0].dq();

            g_first_serial_ddq =
                serial[0].ddq();

            g_first_serial_tau =
                serial[0].tau_est();
        }

        g_have_parallel =
            !parallel.empty();

        if (g_have_parallel)
        {
            g_first_parallel_dq =
                parallel[0].dq();

            g_first_parallel_ddq =
                parallel[0].ddq();

            g_first_parallel_tau =
                parallel[0].tau_est();
        }

        g_have_message = true;
    }

    ++g_count;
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
        << " BOOSTER T2 REAL LOWSTATE PROBE\n"
        << " READ ONLY\n"
        << "============================================================\n"
        << "topic="
        << kLowStateTopic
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

    /*
     * Initialize DDS transport.
     */

    ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

    /*
     * Read-only subscriber.
     */

    ChannelSubscriber<LowState> subscriber(
        kLowStateTopic,
        LowStateHandler);

    subscriber.InitChannel();

    std::this_thread::sleep_for(
        std::chrono::seconds(1));

    const auto matched_writers =
        subscriber.GetMatchedPublicationsCount();

    std::cout
        << "matched_writers="
        << matched_writers
        << std::endl;

    const auto start =
        std::chrono::steady_clock::now();

    std::cout
        << "Collecting LowState..."
        << std::endl;

    while (g_running)
    {
        const auto now =
            std::chrono::steady_clock::now();

        const auto elapsed =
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
        << std::setprecision(4);

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " LOWSTATE RESULT"
        << std::endl;

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << "interrupted="
        << (!g_running)
        << std::endl;

    std::cout
        << "elapsed_seconds="
        << elapsed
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
        << g_have_message
        << std::endl;

    {
        std::lock_guard<std::mutex> lock(
            g_data_mutex);

        if (g_have_message)
        {
            std::cout
                << "serial_motor_count="
                << g_serial_count
                << std::endl;

            std::cout
                << "parallel_motor_count="
                << g_parallel_count
                << std::endl;

            std::cout
                << "imu.rpy="
                << g_rpy[0]
                << ","
                << g_rpy[1]
                << ","
                << g_rpy[2]
                << std::endl;

            std::cout
                << "imu.gyro="
                << g_gyro[0]
                << ","
                << g_gyro[1]
                << ","
                << g_gyro[2]
                << std::endl;

            std::cout
                << "imu.acc="
                << g_acc[0]
                << ","
                << g_acc[1]
                << ","
                << g_acc[2]
                << std::endl;

            if (g_have_serial)
            {
                std::cout
                    << "serial[0].dq="
                    << g_first_serial_dq
                    << std::endl;

                std::cout
                    << "serial[0].ddq="
                    << g_first_serial_ddq
                    << std::endl;

                std::cout
                    << "serial[0].tau_est="
                    << g_first_serial_tau
                    << std::endl;
            }

            if (g_have_parallel)
            {
                std::cout
                    << "parallel[0].dq="
                    << g_first_parallel_dq
                    << std::endl;

                std::cout
                    << "parallel[0].ddq="
                    << g_first_parallel_ddq
                    << std::endl;

                std::cout
                    << "parallel[0].tau_est="
                    << g_first_parallel_tau
                    << std::endl;
            }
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
        matched_writers == 0 &&
        count == 0)
    {
        std::cerr
            << "[FAIL] No Booster LowState writer/message detected"
            << std::endl;

        return 2;
    }

    if (count == 0)
    {
        std::cerr
            << "[FAIL] Writer matched but no LowState message received"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] rt/low_state writer detected"
        << std::endl;

    std::cout
        << "[PASS] LowState messages received"
        << std::endl;

    std::cout
        << "[PASS] LowState rate measured"
        << std::endl;

    std::cout
        << "[PASS] IMU fields readable"
        << std::endl;

    std::cout
        << "[PASS] Motor-state fields readable"
        << std::endl;

    std::cout
        << "[PASS] Section 08 real LowState probe"
        << std::endl;

    return 0;
}
