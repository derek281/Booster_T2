#include "booster_t2/profile.hpp"

namespace booster_t2 {

const char* toString(
    StartupProfile profile)
{
    switch (profile)
    {
        case StartupProfile::MOCK:
            return "mock";

        case StartupProfile::REAL_READONLY:
            return "real-readonly";

        case StartupProfile::REAL_COMMAND:
            return "real-command";

        case StartupProfile::UNKNOWN:
            return "unknown";
    }

    return "unknown";
}

StartupProfile profileFromString(
    const std::string& value)
{
    if (value == "mock")
    {
        return StartupProfile::MOCK;
    }

    if (value == "real-readonly")
    {
        return StartupProfile::REAL_READONLY;
    }

    if (value == "real-command")
    {
        return StartupProfile::REAL_COMMAND;
    }

    return StartupProfile::UNKNOWN;
}

}  // namespace booster_t2
