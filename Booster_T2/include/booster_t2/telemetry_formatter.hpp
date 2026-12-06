#pragma once

#include <string>

#include "booster_t2/telemetry_record.hpp"

namespace booster_t2 {

class TelemetryFormatter
{
public:
    std::string recordToJson(
        const TelemetryRecord& record) const;

    std::string resultToJson(
        const TelemetryWriteResult& result) const;

    static std::string escapeJsonString(
        const std::string& input);
};

}  // namespace booster_t2
