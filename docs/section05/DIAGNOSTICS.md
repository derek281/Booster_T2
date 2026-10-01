# Booster T2 Diagnostics Layer

## Purpose

The diagnostics layer converts robot state and health into one common
application representation.

Consumers can include:

- command-line tools
- dashboard backend
- log recorder
- ROS 2 bridge
- REST API
- automated acceptance tests

## Inputs

StateStore snapshot

plus

HealthMonitor result

## Outputs

Text

and

JSON

## Current source

MockStateSource

## Future source

Booster DDS subscribers

STATUS:

PENDING — REAL BOOSTER T2 REQUIRED

The diagnostics format itself is hardware independent.

When the real robot is available, only the state producer changes:

MockStateSource

becomes

Booster DDS state source

while the StateStore, HealthMonitor, and DiagnosticsBuilder remain the same.

