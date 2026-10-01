# Booster T2 State Health Model

## Purpose

The application must never assume that previously received robot state
is still current.

Every state stream has:

- valid flag
- timestamp
- age
- timeout
- health state

## Health states

UNKNOWN

No valid sample has been received yet.

OK

A valid sample exists and its age is within the configured timeout.

STALE

A valid sample exists but it is older than the allowed timeout.

DISCONNECTED

The robot connection itself is considered unavailable.

## Initial software-only thresholds

IMU:
500 ms

Battery:
5 s

Odometry:
1 s

Fall state:
1 s

Remote controller:
1 s

Joint state:
1 s

These are initial application defaults only.

They must be validated and possibly adjusted using the real Booster T2
message rates later.

## Hardware validation

STATUS: PENDING

When the physical Booster T2 becomes available:

1. Measure actual IMU receive frequency.
2. Measure battery update frequency.
3. Measure odometry frequency.
4. Measure joint state frequency.
5. Measure fall-state frequency.
6. Measure remote-controller frequency.
7. Determine expected jitter.
8. Select timeout values.
9. Disconnect network intentionally.
10. Verify STALE/DISCONNECTED transitions.
11. Reconnect.
12. Verify recovery to OK.

