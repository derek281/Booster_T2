#include <iostream>

#include <termios.h>
#include <unistd.h>

#include <booster/robot/common/robot_shared.hpp>

#include "booster_t2/keyboard_teleop_evaluator.hpp"
#include "booster_t2/keyboard_teleop_formatter.hpp"
#include "booster_t2/keyboard_teleop_mapper.hpp"

namespace {

class TerminalRawMode
{
public:
    TerminalRawMode()
    {
        if (!isatty(STDIN_FILENO))
        {
            return;
        }

        if (
            tcgetattr(
                STDIN_FILENO,
                &original_) != 0)
        {
            return;
        }

        termios raw =
            original_;

        raw.c_lflag &=
            static_cast<tcflag_t>(
                ~(ICANON | ECHO));

        raw.c_cc[VMIN] = 1;
        raw.c_cc[VTIME] = 0;

        if (
            tcsetattr(
                STDIN_FILENO,
                TCSANOW,
                &raw) == 0)
        {
            active_ = true;
        }
    }

    ~TerminalRawMode()
    {
        restore();
    }

    void restore()
    {
        if (active_)
        {
            tcsetattr(
                STDIN_FILENO,
                TCSANOW,
                &original_);

            active_ = false;
        }
    }

private:
    termios original_{};
    bool active_ = false;
};

}  // namespace

int main()
{
    using namespace booster_t2;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 KEYBOARD TELEOP — MOCK MODE\n"
        << " NO ROBOT COMMANDS ARE SENT\n"
        << "============================================================\n"
        << " W/S     forward/backward\n"
        << " A/D     left/right\n"
        << " Q/E     yaw left/right\n"
        << " SPACE   stop\n"
        << " X/ESC   stop and quit\n"
        << "============================================================\n"
        << std::flush;

    KeyboardTeleopMapper mapper;
    KeyboardTeleopEvaluator evaluator;
    KeyboardTeleopFormatter formatter;

    /*
     * Synthetic authorized context.
     * This executable has no B1LocoClient and cannot move hardware.
     */
    LocomotionSupervisorContext context;

    context.enable_hardware = true;
    context.enable_commands = true;
    context.explicit_execute = true;
    context.operator_deadman = true;
    context.service_available = true;
    context.state_fresh = true;
    context.mode_query_valid = true;

    context.current_mode =
        static_cast<int>(
            booster::robot::RobotMode::kWalking);

    TerminalRawMode terminal;

    while (true)
    {
        char key = '\0';

        const ssize_t n =
            ::read(
                STDIN_FILENO,
                &key,
                1);

        if (n != 1)
        {
            std::cout
                << "\n[STOP] input unavailable"
                << std::endl;

            break;
        }

        const auto event =
            mapper.map(key);

        const auto decision =
            evaluator.evaluate(
                event,
                context);

        if (
            event.action !=
            KeyboardTeleopAction::INVALID)
        {
            std::cout
                << "\n"
                << formatter.toText(
                       decision)
                << std::flush;
        }

        if (decision.stop_required)
        {
            std::cout
                << "mock_zero_command=(0,0,0)\n"
                << std::flush;
        }

        if (decision.quit_requested)
        {
            break;
        }
    }

    std::cout
        << "\n[PASS] mock keyboard teleop closed with zero-stop intent"
        << std::endl;

    return 0;
}
