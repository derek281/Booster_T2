# Booster T2 Discovery Model

## Purpose

The discovery layer identifies a Booster robot before higher-level
application functions use it.

No physical Booster T2 is required for this software model.

## DiscoveryStatus

UNKNOWN

Initial state.

FOUND

A robot was discovered and identity data is valid.

NOT_FOUND

Discovery completed but no matching robot was found.

TIMEOUT

Discovery did not complete within the allowed timeout.

HARDWARE_PENDING

Real discovery cannot be attempted because the physical Booster T2
or robot network is unavailable.

ERROR

Discovery failed because of a software, configuration, DDS, or network
error.

## RobotIdentity

Fields:

- robot_name
- model
- serial_number
- software_version
- sdk_compatible_version
- network_interface
- robot_address
- domain_id
- valid

Important:

Some of these fields may not actually be provided by the Booster SDK.

When the physical robot is available, each field must be verified
against the real SDK/API.

Unsupported fields should remain empty rather than being invented.

## DiscoveryResult

Contains:

- discovery status
- robot identity
- human-readable message
- start timestamp
- finish timestamp
- duration

## DiscoveryInterface

Both mock and real implementations will use the same interface.

Future design:

    DiscoveryInterface
            |
            +---- MockDiscovery
            |
            +---- BoosterDiscovery
                       |
                       +---- DDS / SDK
                            PENDING

