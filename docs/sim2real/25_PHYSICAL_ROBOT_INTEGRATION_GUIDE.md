# Physical robot integration

1. Validate exact Jetson OS/ABI, firmware, SDK and real topic inventory using the [physical commissioning guide](../physical_robot_troubleshooting/17_PHYSICAL_ROBOT_COMMISSIONING_GUIDE.md).
2. Start a command-free observation graph. Collect stationarity, timestamps, orientation and joint directions under the approved safe procedure.
3. Use SHADOW to compare a labeled fixture against observed states. Log any mismatch without trying to command correction.
4. Preview locomotion intent from a recorded route and compare coordinate directions, units and limits. Review supported vendor semantics and all active command owners.
5. Separately authorize a supervised trial only after passive, mock, loss, stop and restart tests are signed off. No dynamic physical tests were authorized in this documentation turn.
