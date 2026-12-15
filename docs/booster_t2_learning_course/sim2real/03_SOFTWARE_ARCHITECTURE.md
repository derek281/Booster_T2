# Sim-to-Real · Software Architecture

The installed capture and stationary scan tools are evidence-gathering entry points. The native input monitor is its own package.

```mermaid
flowchart LR
  N0["setup.py"]
  N1["capture.py"]
  N2["stationary_scan.py"]
  N3["setup.py"]
  N0 --> N1 --> N2 --> N3
```

This is the reading sequence. Direct calls and process/message boundaries are identified in the next chapter.

[Course index](../00_START_HERE.md)
