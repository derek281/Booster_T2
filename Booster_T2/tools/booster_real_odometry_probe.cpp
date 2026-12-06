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
#include <booster/idl/b1/Odometer.h>
#include <booster/robot/b1/b1_api_const.hpp>

namespace {

using booster::robot::ChannelFactory;
using booster::robot::ChannelSubscriber;
using booster_interface::msg::Odometer;

std::atomic<bool> g_running{true};

std::atomic<uint64_t> g_count{0};

std::mutex g_mutex;

bool g_have_sample = false;

double g_x = 0.0;
double g_y = 0.0;
double g_theta = 0.0;

bool g_have_previous = false;

double g_previous_x = 0.0;
double g_previous_y = 0.0;
double g_previous_theta = 0.0;

double g_max_position_jump = 0.0;
double g_max_theta_jump = 0.0;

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

    const auto* odom =
        static_cast<const Odometer*>(msg);

    const double x =
        odom->x();

    const double y =
        odom->y();

    const double theta =
        odom->theta();

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        if (g_have_previous)
        {
            const double dx =
                x - g_previous_x;

            const double dy =
                y - g_previous_y;

            const double dtheta =
                theta -
                g_previous_theta;

            const double distance =
                std::sqrt(
                    dx * dx +
                    dy * dy);

            if (
                distance >
                g_max_position_jump)
            {
                g_max_position_jump =
                    distance;
            }

            if (
                std::abs(dtheta) >
                g_max_theta_jump)
            {
                g_max_theta_jump =
                    std::abs(dtheta);
            }
        }

        g_previous_x =
            x;

        g_previous_y =
            y;

        g_previous_theta =
            theta;

        g_have_previous =
            true;

        g_x =
            x;

        g_y =
            y;

        g_theta =
            theta;

        g_have_sample =
            true;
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
        << " BOOSTER T2 REAL ODOMETRY PROBE\n"
        << " READ ONLY\n"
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
        << "publishers_created=0\n"
        << "motion_commands_sent=0\n"
        << "============================================================"
        << std::endl;

    ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

    ChannelSubscriber<Odometer> subscriber(
        booster::robot::b1::kTopicOdometerState,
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
        << "Collecting odometry..."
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

    bool finite = false;

    std::cout
        << std::fixed
        << std::setprecision(6);

    std::cout
        << "============================================================"
        << std::endl;

    std::cout
        << " ODOMETRY RESULT"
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

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        if (g_have_sample)
        {
            std::cout
                << "x="
                << g_x
                << std::endl;

            std::cout
                << "y="
                << g_y
                << std::endl;

            std::cout
                << "theta="
                << g_theta
                << std::endl;

            finite =
                std::isfinite(g_x) &&
                std::isfinite(g_y) &&
                std::isfinite(g_theta);

            std::cout
                << "finite="
                << finite
                << std::endl;

            std::cout
                << "max_position_jump="
                << g_max_position_jump
                << std::endl;

            std::cout
                << "max_theta_jump="
                << g_max_theta_jump
                << std::endl;
        }
    }

    std::cout
        << "publishers_created=0"
        << std::endl;

    std::cout
        << "motion_commands_sent=0"
        << std::endl;

    subscriber.CloseChannel();

    if (
        matched == 0 &&
        count == 0)
    {
        std::cerr
            << "[FAIL] No Booster odometry writer detected"
            << std::endl;

        return 2;
    }

    if (count == 0)
    {
        std::cerr
            << "[FAIL] No odometry samples received"
            << std::endl;

        return 3;
    }

    if (!finite)
    {
        std::cerr
            << "[FAIL] Odometry contains non-finite values"
            << std::endl;

        return 4;
    }

    std::cout
        << "[PASS] odometry writer detected"
        << std::endl;

    std::cout
        << "[PASS] odometry samples received"
        << std::endl;

    std::cout
        << "[PASS] odometry rate measured"
        << std::endl;

    std::cout
        << "[PASS] x readable"
        << std::endl;

    std::cout
        << "[PASS] y readable"
        << std::endl;

    std::cout
        << "[PASS] theta readable"
        << std::endl;

    std::cout
        << "[PASS] finite-value validation"
        << std::endl;

    std::cout
        << "[PASS] Section 10 real odometry probe"
        << std::endl;

    return 0;
}
