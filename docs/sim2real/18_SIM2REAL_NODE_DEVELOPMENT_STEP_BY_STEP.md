# Develop a new node step by step

| Stage | Work / expected result | File or test artifact |
| --- | --- | --- |
| 1–3 | Extend the existing ament Python package, register executable, add explicit fixture parameters | setup.py, package.xml and mock_audit.yaml diff |
| 4–6 | Isolate simulator producer and verified physical observation, set immutable sample schema and clocks | WalkIO and JointSample; inspect original sensor type |
| 7–9 | Map source names, calibrate axis/units and build observation masks with no guessed values | Mapping guide, synthetic reordered sample |
| 10–12 | Define command meaning, finite/range/freshness checks and reject unknown observations | Audit.submit, validator tests |
| 13–14 | Keep simulator control on its own ROS domain and use memory-only mock output | Existing walk launcher and MockBackend |
| 15–16 | Reuse C++ vendor bridge only after interface and stop validation. Define ownership, failure and reconnect policy | SDK and safety chapters |
| 17–18 | Publish only status and launch the educational mock with explicit configuration | mock_audit.py and launch proposal |
| 19–20 | Run pure tests, isolated ROS fixtures and passive physical commissioning | Acceptance and physical integration chapters |

Stages involving actual robot state, source-authenticated authorization and SDK integration need independent hardware evidence. The proposed complete mock code implements fixture intake, named ordering, timing, memory-only submission, status and stop-on-loss at the mock boundary. It leaves the supported walking and SLAM implementations untouched.
