# Booster T2 Local Continuous Integration

## Baseline

- Ubuntu 22.04
- ROS 2 Humble
- Python 3.10
- WSL2 x86_64
- OCR baseline: v0.3.0-ocr-offline

## Usage

Run from the project root:

```bash
./03_validation/ci/run_ci.sh quick
./03_validation/ci/run_ci.sh full
./03_validation/ci/run_ci.sh offline
```

## Profiles

### Quick

- Dependency verification
- Static package verification
- Unit regression tests
- Requires an existing installed workspace

### Full

- Dependency verification
- ROS 2 package build
- Static package verification
- Unit and real inference tests
- Production runtime verification
- JSON and annotation verification
- Graceful production shutdown

### Offline

Runs the full verification workflow inside isolated
network and IPC namespaces.

Only the loopback network interface is enabled.
No external network access is required.

## Reports

Each execution creates a timestamped directory under:

    03_validation/ci/reports/

Reports include:

- Individual stage logs
- Pytest JUnit XML
- JSON summary
- Markdown summary

## Policy

- No automatic package installation
- Local OCR models only
- Stop on critical verification failure
- No physical robot required
- No automatic production source modifications

## Limitations

This CI configuration targets the current Humble
development environment. ARM64 and ROS 2 Kilted
deployment require separate verification.
