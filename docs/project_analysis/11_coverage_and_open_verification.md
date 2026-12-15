# Coverage and open verification

[Complete project analysis](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)

## 11. Coverage and open verification

- Visible files and directory symlinks inventoried **52,154**.
- Working-tree project source/configuration files with line annotations **1,251**. Installed external launch files annotated **1**.
- ROS 2 package manifests covered **9**. Operating cases covered **13**.
- Unique static literal spellings by endpoint kind. Node/package pairs **69**, topic names **52**, service names **4**, action names **1**. Callback file/expression pairs **104**.
- ROS and auxiliary registration/call sites indexed **1,170**. Number of incomplete or unreadable source candidates **0**.
- The endpoint counts count recovered source spellings, including relative names and tests, and do not represent resolved active ROS graph cardinality. Dynamic endpoints and compiled RTAB-Map internals remain open.
- The line atlas covers identified readable project source and configuration. Vendor copies, opaque artifacts and generated dependencies are inventoried without vendor implementation line tables. The installed RTAB-Map launch is the explicit dependency exception.
- Human semantic confirmation is partial. The generated annotations and reference tables contain conservative syntax explanations and static candidates; they cannot replace inspection of all downstream behavior, C++ overload/dispatch, physical topic discovery or per-line failure analysis.
- Hardware-only checks remain open for original firmware camera topics, hardware timestamps, DDS availability and QoS, joint direction and ordering, and safe response to vendor locomotion commands.

Filesystem boundaries inaccessible to the current account:

- [Errno 13] Permission denied: './Booster_T2/revo2_setup/01_online/debs/amd64/partial'

