#include <cerrno>
#include <cstring>
#include <fcntl.h>
#include <iostream>
#include <string>

#include <linux/joystick.h>
#include <sys/ioctl.h>
#include <unistd.h>

int main(
    int argc,
    char** argv)
{
    const std::string device =
        argc >= 2
            ? argv[1]
            : "/dev/input/js0";

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 SECTION 29 GAMEPAD DEVICE PROBE\n"
        << " READ-ONLY DEVICE DISCOVERY\n"
        << " NO ROBOT MOTION\n"
        << "============================================================\n"
        << "device="
        << device
        << "\n"
        << "robot_motion_enabled=false\n"
        << "Move_called=false\n"
        << "MoveCommand_called=false\n"
        << "ChangeMode_called=false\n"
        << "motion_commands_sent=0\n"
        << "============================================================"
        << std::endl;

    const int fd =
        ::open(
            device.c_str(),
            O_RDONLY |
            O_NONBLOCK);

    if (fd < 0)
    {
        std::cout
            << "[REAL TEST NOT READY] "
            << "Cannot open gamepad: "
            << std::strerror(errno)
            << std::endl;

        return 2;
    }

    unsigned char axes = 0;
    unsigned char buttons = 0;

    char name[128] = {};

    const int axes_rc =
        ioctl(
            fd,
            JSIOCGAXES,
            &axes);

    const int buttons_rc =
        ioctl(
            fd,
            JSIOCGBUTTONS,
            &buttons);

    const int name_rc =
        ioctl(
            fd,
            JSIOCGNAME(sizeof(name)),
            name);

    std::cout
        << "axes_ioctl_rc="
        << axes_rc
        << "\n"
        << "buttons_ioctl_rc="
        << buttons_rc
        << "\n"
        << "name_ioctl_rc="
        << name_rc
        << "\n"
        << "axes="
        << static_cast<int>(axes)
        << "\n"
        << "buttons="
        << static_cast<int>(buttons)
        << "\n"
        << "name="
        << (
            name_rc >= 0
                ? name
                : "")
        << "\n"
        << "motion_commands_sent=0"
        << std::endl;

    ::close(fd);

    if (
        axes_rc < 0 ||
        buttons_rc < 0)
    {
        std::cout
            << "[REVIEW] Gamepad metadata query failed"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] gamepad read-only discovery"
        << std::endl;

    return 0;
}
