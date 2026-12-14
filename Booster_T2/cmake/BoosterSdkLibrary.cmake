# Select the archive for the CMake target, including cross builds.
string(TOLOWER "${CMAKE_SYSTEM_PROCESSOR}" BOOSTER_SDK_PROCESSOR)
if(BOOSTER_SDK_PROCESSOR MATCHES "^(x86_64|amd64)$")
    set(BOOSTER_SDK_ARCH x86_64)
elseif(BOOSTER_SDK_PROCESSOR MATCHES "^(aarch64|arm64)$")
    set(BOOSTER_SDK_ARCH aarch64)
else()
    message(FATAL_ERROR "Unsupported Booster SDK target architecture: ${CMAKE_SYSTEM_PROCESSOR}")
endif()

set(BOOSTER_SDK_LIBRARY "${BOOSTER_SDK_ROOT}/lib/${BOOSTER_SDK_ARCH}/libbooster_robotics_sdk.a"
    CACHE FILEPATH "Booster Robotics SDK archive for the target architecture")
if(NOT EXISTS "${BOOSTER_SDK_LIBRARY}")
    message(FATAL_ERROR "Booster SDK library not found: ${BOOSTER_SDK_LIBRARY}")
endif()
