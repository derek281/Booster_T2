#include "booster_t2/remote_controller_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
RemoteControllerFormatter::toText(
    const RemoteControllerSample& s,
    const RemoteControllerStatus& h,
    const RemoteControllerValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "health="
        << remoteControllerHealthToString(h.health)
        << "\n"

        << "connected="
        << (s.connected ? "true" : "false")
        << "\n"

        << "valid="
        << (s.valid ? "true" : "false")
        << "\n"

        << "event="
        << s.event
        << "\n"

        << "event_name="
        << remoteControllerEventToString(s.event)
        << "\n"

        << "lx=" << s.lx << "\n"
        << "ly=" << s.ly << "\n"
        << "rx=" << s.rx << "\n"
        << "ry=" << s.ry << "\n"

        << "a=" << s.a << "\n"
        << "b=" << s.b << "\n"
        << "x=" << s.x << "\n"
        << "y=" << s.y << "\n"

        << "lb=" << s.lb << "\n"
        << "rb=" << s.rb << "\n"
        << "lt=" << s.lt << "\n"
        << "rt=" << s.rt << "\n"

        << "ls=" << s.ls << "\n"
        << "rs=" << s.rs << "\n"

        << "back=" << s.back << "\n"
        << "start=" << s.start << "\n"

        << "hat_c=" << s.hat_c << "\n"
        << "hat_u=" << s.hat_u << "\n"
        << "hat_d=" << s.hat_d << "\n"
        << "hat_l=" << s.hat_l << "\n"
        << "hat_r=" << s.hat_r << "\n"

        << "hat_lu=" << s.hat_lu << "\n"
        << "hat_ld=" << s.hat_ld << "\n"
        << "hat_ru=" << s.hat_ru << "\n"
        << "hat_rd=" << s.hat_rd << "\n"

        << "reserved="
        << static_cast<unsigned int>(s.reserved)
        << "\n"

        << "axes_in_range="
        << (v.axes_in_range ? "true" : "false")
        << "\n"

        << "validation="
        << (v.overall_valid ? "PASS" : "FAIL")
        << "\n"

        << "source="
        << s.source
        << "\n";

    return out.str();
}

std::string
RemoteControllerFormatter::toJson(
    const RemoteControllerSample& s,
    const RemoteControllerStatus& h,
    const RemoteControllerValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"health\":\""
        << remoteControllerHealthToString(h.health)
        << "\","

        << "\"connected\":"
        << (s.connected ? "true" : "false")
        << ","

        << "\"valid\":"
        << (s.valid ? "true" : "false")
        << ","

        << "\"event\":"
        << s.event
        << ","

        << "\"event_name\":\""
        << remoteControllerEventToString(s.event)
        << "\","

        << "\"axes\":{"
        << "\"lx\":" << s.lx << ","
        << "\"ly\":" << s.ly << ","
        << "\"rx\":" << s.rx << ","
        << "\"ry\":" << s.ry
        << "},"

        << "\"buttons\":{"
        << "\"a\":" << (s.a ? "true" : "false") << ","
        << "\"b\":" << (s.b ? "true" : "false") << ","
        << "\"x\":" << (s.x ? "true" : "false") << ","
        << "\"y\":" << (s.y ? "true" : "false") << ","
        << "\"lb\":" << (s.lb ? "true" : "false") << ","
        << "\"rb\":" << (s.rb ? "true" : "false") << ","
        << "\"lt\":" << (s.lt ? "true" : "false") << ","
        << "\"rt\":" << (s.rt ? "true" : "false") << ","
        << "\"ls\":" << (s.ls ? "true" : "false") << ","
        << "\"rs\":" << (s.rs ? "true" : "false") << ","
        << "\"back\":" << (s.back ? "true" : "false") << ","
        << "\"start\":" << (s.start ? "true" : "false")
        << "},"

        << "\"hat\":{"
        << "\"c\":" << (s.hat_c ? "true" : "false") << ","
        << "\"u\":" << (s.hat_u ? "true" : "false") << ","
        << "\"d\":" << (s.hat_d ? "true" : "false") << ","
        << "\"l\":" << (s.hat_l ? "true" : "false") << ","
        << "\"r\":" << (s.hat_r ? "true" : "false") << ","
        << "\"lu\":" << (s.hat_lu ? "true" : "false") << ","
        << "\"ld\":" << (s.hat_ld ? "true" : "false") << ","
        << "\"ru\":" << (s.hat_ru ? "true" : "false") << ","
        << "\"rd\":" << (s.hat_rd ? "true" : "false")
        << "},"

        << "\"reserved\":"
        << static_cast<unsigned int>(s.reserved)
        << ","

        << "\"axes_in_range\":"
        << (v.axes_in_range ? "true" : "false")
        << ","

        << "\"validation_pass\":"
        << (v.overall_valid ? "true" : "false")
        << ","

        << "\"source\":\""
        << s.source
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
