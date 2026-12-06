# Section 33 — Reusable Booster T2 Wrapper / API

## Purpose

Section 33 provides one reusable application-facing Booster T2 wrapper.

The wrapper coordinates already validated project capabilities without creating a
new robot motion controller or a replacement safety controller.

## Responsibilities

The wrapper provides:

- initialization state
- application-state integration
- capability reporting
- status snapshots
- high-level operation requests
- dry-run behavior
- explicit execution enable
- injectable operation backends
- operation result history
- JSON formatting

## Backend model

The wrapper itself does not contain robot control algorithms.

Physical execution is delegated through injected backends.

A real backend may later bind a wrapper operation to an already validated
official Booster high-level API path.

The wrapper does not invent gait, whole-body control, impedance control,
trajectory control, direct leg control, or joint torque control.

## Default behavior

Execution is disabled after initialization.

Requests are dry-run unless `execute=true`.

Even when a request asks for execution, the wrapper rejects it until execution
has explicitly been enabled.

Non-stop operations require application state ACTIVE.

Capabilities must also explicitly advertise support for the requested operation.

## Safety boundary

This layer is application orchestration only.

It is not a replacement for:

- Booster built-in safety
- validated Section 17 supervisory gating
- official high-level SDK validation
- device-specific command safeguards

Real command execution remains the responsibility of an injected validated
backend.

## Current software acceptance

Section 33 can be completely software-tested without a physical Booster T2.
