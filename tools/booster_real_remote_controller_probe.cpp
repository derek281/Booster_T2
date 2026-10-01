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
#include <booster/idl/b1/RemoteControllerState.h>
#include <booster/robot/b1/b1_api_const.hpp>

namespace {

using booster::robot::ChannelFactory;
using booster::robot::ChannelSubscriber;
using booster_interface::msg::RemoteControllerState;

constexpr const char* kTopic =
    "rt/remote_controller_state";

std::atomic<bool> g_running{true};
std::atomic<uint64_t> g_count{0};

std::mutex g_mutex;

bool g_have_sample = false;

uint32_t g_event = 0;

float g_lx = 0.0F;
float g_ly = 0.0F;
float g_rx = 0.0F;
float g_ry = 0.0F;

bool g_a = false;
bool g_b = false;
bool g_x = false;
bool g_y = false;

bool g_lb = false;
bool g_rb = false;
bool g_lt = false;
bool g_rt = false;

bool g_ls = false;
bool g_rs = false;

bool g_back = false;
bool g_start = false;

bool g_hat_c = false;
bool g_hat_u = false;
bool g_hat_d = false;
bool g_hat_l = false;
bool g_hat_r = false;

bool g_hat_lu = false;
bool g_hat_ld = false;
bool g_hat_ru = false;
bool g_hat_rd = false;

uint8_t g_reserved = 0;

void SignalHandler(int)
{
    g_running = false;
}

const char* EventName(uint32_t event)
{
    switch (event)
    {
        case booster::robot::b1::RemoteControllerEvent::NONE:
            return "NONE";

        case booster::robot::b1::RemoteControllerEvent::AXIS:
            return "AXIS";

        case booster::robot::b1::RemoteControllerEvent::HAT:
            return "HAT";

        case booster::robot::b1::RemoteControllerEvent::BUTTON_DOWN:
            return "BUTTON_DOWN";

        case booster::robot::b1::RemoteControllerEvent::BUTTON_UP:
            return "BUTTON_UP";

        case booster::robot::b1::RemoteControllerEvent::REMOVE:
            return "REMOVE";

        default:
            return "UNKNOWN_EVENT";
    }
}

void Handler(const void* msg)
{
    if (msg == nullptr)
    {
        return;
    }

    const auto* s =
        static_cast<const RemoteControllerState*>(
            msg);

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        g_event = s->event();

        g_lx = s->lx();
        g_ly = s->ly();
        g_rx = s->rx();
        g_ry = s->ry();

        g_a = s->a();
        g_b = s->b();
        g_x = s->x();
        g_y = s->y();

        g_lb = s->lb();
        g_rb = s->rb();
        g_lt = s->lt();
        g_rt = s->rt();

        g_ls = s->ls();
        g_rs = s->rs();

        g_back = s->back();
        g_start = s->start();

        g_hat_c = s->hat_c();
        g_hat_u = s->hat_u();
        g_hat_d = s->hat_d();
        g_hat_l = s->hat_l();
        g_hat_r = s->hat_r();

        g_hat_lu = s->hat_lu();
        g_hat_ld = s->hat_ld();
        g_hat_ru = s->hat_ru();
        g_hat_rd = s->hat_rd();

        g_reserved = s->reserved();

        g_have_sample = true;
    }

    ++g_count;
}

}  // namespace

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <network_interface> [domain_id] [seconds]"
            << std::endl;

        return 1;
    }

    std::signal(SIGINT, SignalHandler);
    std::signal(SIGTERM, SignalHandler);

    const std::string interface =
        argv[1];

    int domain_id =
        argc >= 3 ? std::atoi(argv[2]) : 0;

    int duration_seconds =
        argc >= 4 ? std::atoi(argv[3]) : 10;

    if (
        interface.empty() ||
        duration_seconds <= 0)
    {
        return 1;
    }

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REAL REMOTE CONTROLLER PROBE\n"
        << " READ ONLY\n"
        << "============================================================\n"
        << "topic="
        << kTopic
        << "\n"
        << "interface="
        << interface
        << "\n"
        << "domain_id="
        << domain_id
        << "\n"
        << "publishers_created=0\n"
        << "motion_commands_sent=0\n"
        << "============================================================"
        << std::endl;

    ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    ChannelSubscriber<RemoteControllerState>
        subscriber(
            kTopic,
            Handler);

    subscriber.InitChannel();

    std::this_thread::sleep_for(
        std::chrono::seconds(1));

    auto matched =
        subscriber.GetMatchedPublicationsCount();

    std::cout
        << "matched_writers="
        << matched
        << std::endl;

    const auto start =
        std::chrono::steady_clock::now();

    while (g_running)
    {
        const double elapsed =
            std::chrono::duration<double>(
                std::chrono::steady_clock::now() -
                start).count();

        if (
            elapsed >=
            static_cast<double>(duration_seconds))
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
            ? static_cast<double>(count) / elapsed
            : 0.0;

    bool finite = false;
    bool axes_in_range = false;

    std::cout
        << std::fixed
        << std::setprecision(4);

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

    std::cout
        << "interrupted="
        << (!g_running)
        << std::endl;

    {
        std::lock_guard<std::mutex> lock(
            g_mutex);

        if (g_have_sample)
        {
            finite =
                std::isfinite(g_lx) &&
                std::isfinite(g_ly) &&
                std::isfinite(g_rx) &&
                std::isfinite(g_ry);

            axes_in_range =
                g_lx >= -1.10F &&
                g_lx <= 1.10F &&
                g_ly >= -1.10F &&
                g_ly <= 1.10F &&
                g_rx >= -1.10F &&
                g_rx <= 1.10F &&
                g_ry >= -1.10F &&
                g_ry <= 1.10F;

            std::cout
                << "event="
                << g_event
                << std::endl;

            std::cout
                << "event_name="
                << EventName(g_event)
                << std::endl;

            std::cout
                << "lx=" << g_lx
                << " ly=" << g_ly
                << " rx=" << g_rx
                << " ry=" << g_ry
                << std::endl;

            std::cout
                << "A=" << g_a
                << " B=" << g_b
                << " X=" << g_x
                << " Y=" << g_y
                << std::endl;

            std::cout
                << "LB=" << g_lb
                << " RB=" << g_rb
                << " LT=" << g_lt
                << " RT=" << g_rt
                << std::endl;

            std::cout
                << "LS=" << g_ls
                << " RS=" << g_rs
                << " BACK=" << g_back
                << " START=" << g_start
                << std::endl;

            std::cout
                << "HAT_C=" << g_hat_c
                << " HAT_U=" << g_hat_u
                << " HAT_D=" << g_hat_d
                << " HAT_L=" << g_hat_l
                << " HAT_R=" << g_hat_r
                << std::endl;

            std::cout
                << "HAT_LU=" << g_hat_lu
                << " HAT_LD=" << g_hat_ld
                << " HAT_RU=" << g_hat_ru
                << " HAT_RD=" << g_hat_rd
                << std::endl;

            std::cout
                << "reserved="
                << static_cast<unsigned int>(
                       g_reserved)
                << std::endl;

            std::cout
                << "finite="
                << finite
                << std::endl;

            std::cout
                << "axes_in_range="
                << axes_in_range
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
        std::cout
            << "[REAL TEST NOT READY] "
            << "No remote-controller writer detected"
            << std::endl;

        return 2;
    }

    if (count == 0)
    {
        std::cout
            << "[REAL TEST NOT READY] "
            << "No remote-controller messages received"
            << std::endl;

        return 3;
    }

    if (!finite || !axes_in_range)
    {
        std::cerr
            << "[FAIL] Received controller data invalid"
            << std::endl;

        return 4;
    }

    std::cout
        << "[PASS] remote-controller writer detected"
        << std::endl;

    std::cout
        << "[PASS] remote-controller messages received"
        << std::endl;

    std::cout
        << "[PASS] axes readable"
        << std::endl;

    std::cout
        << "[PASS] buttons readable"
        << std::endl;

    std::cout
        << "[PASS] hat readable"
        << std::endl;

    std::cout
        << "[PASS] Section 11 real test"
        << std::endl;

    return 0;
}
