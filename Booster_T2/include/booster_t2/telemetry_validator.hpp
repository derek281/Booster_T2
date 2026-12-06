#pragma once

#include <string>

#include "booster_t2/telemetry_record.hpp"

namespace booster_t2 {

class TelemetryValidator
{
public:
    TelemetryWriteStatus validate(
        const TelemetryRecordInput& input,
        std::string& reason) const;

    static bool isValidSource(
        const std::string& source);

    static bool isJsonObject(
        const std::string& text);
};

}  // namespace booster_t2
