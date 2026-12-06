#include <iostream>
#include <string>

#include "booster_t2/extended_action_capability.hpp"
#include "booster_t2/extended_action_formatter.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        if (std::string(argv[i]) == "--json")
        {
            json = true;
        }
    }

    const auto catalog =
        booster_t2::makeT2ExtendedActionCatalog();

    booster_t2::ExtendedActionFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(catalog)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(catalog);
    }

    return 0;
}
