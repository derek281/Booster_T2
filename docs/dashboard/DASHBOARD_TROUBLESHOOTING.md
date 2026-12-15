# Dashboard troubleshooting

Check the profile banner and active robot first. Verify backend /api/health, then websocket connection, then the page-specific data source. A browser waiting on a fresh stream is different from a failed ROS subscriber.

- [Port already in use](faults/PORT_IN_USE.md)
- [Missing camera, joints or simulation windows](faults/NO_VIRTUAL_STREAM.md)
- [ROS monitoring refuses movement](faults/MONITORING_COMMAND_REFUSED.md)
- [Motion library missing](faults/RETARGET_LIBRARY_UNAVAILABLE.md)
- [DDS participant allocation failed](faults/DDS_PARTICIPANT_ALLOCATION.md)


[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
