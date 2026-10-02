# Booster T2 Section 30

## Telemetry logger

Section 30 is an observation/storage component.

It has no robot command authority.

## Record format

One JSON object per line:

    {
      "timestamp_ns": ...,
      "sequence": ...,
      "source": "...",
      "payload": { ... }
    }

The payload is an existing source JSON object.

Section 30 does not force every robot subsystem into one large
telemetry structure.

## Sources

Example sources include:

    mode/status
    low-level state
    IMU
    odometry
    remote-controller state
    arm state
    locomotion supervisor
    keyboard teleop
    gamepad teleop
    action validation
    action sequence
    trained trajectory status

The logger records only data explicitly passed to it.

It does not scan environment variables, the home directory, passwords,
tokens, secrets, or unrelated files.

## JSON Lines

The logger uses JSON Lines / JSONL.

Advantages:

    one telemetry record per line
    append-only writes
    interrupted process does not invalidate the entire log
    records are independently parseable
    easy streaming into future analysis tools

## Sequence

Sequence numbers begin at one.

On startup, the logger inspects:

    active.jsonl
    active.jsonl.1

and continues after the highest Section 30 sequence found.

## Validation

The logger rejects:

    zero timestamp
    empty source
    unsupported source characters
    incomplete/non-object payload
    record larger than configured active-file limit

Final JSONL validity is additionally covered by acceptance testing with
Python's JSON parser.

## Flush policy

Default:

    flush after every record

This favors telemetry durability over maximum disk throughput.

The policy remains configurable.

## Rotation

Initial deterministic rotation policy:

    telemetry.jsonl
          |
          | file-size threshold exceeded
          v
    telemetry.jsonl.1

Only one rotated generation is retained in Section 30.

A previous `.1` is replaced during the next rotation.

Default active-file limit:

    10 MiB

## Runtime directory

Recommended project runtime path:

    logs/telemetry/

The existing project .gitignore already ignores logs/*.

Generated telemetry must not be committed.

## Excluded command APIs

Section 30 does not call:

    Move()
    MoveCommand()
    ChangeMode()
    ControlGripper()
    ControlDexterousHand()
    built-in motion actions
    LowCmd
    rt/joint_ctrl

No custom gait, balance, or safety controller is introduced.

