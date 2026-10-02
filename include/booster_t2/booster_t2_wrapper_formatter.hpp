#pragma once

#include <string>

#include "booster_t2/booster_t2_wrapper.hpp"


namespace booster_t2
{


class BoosterT2WrapperFormatter
{

public:

    static std::string FormatStatus(
        const WrapperStatusSnapshot& status
    );


    static std::string FormatCapabilities(
        const WrapperCapabilities& capabilities
    );


    static std::string FormatResult(
        const WrapperOperationResult& result
    );


};


}
