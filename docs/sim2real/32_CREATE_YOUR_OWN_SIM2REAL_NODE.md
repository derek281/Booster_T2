# Create your own Sim-to-Real node

Begin with a deterministic pure core and test a reordered sample. Specify inputs, units and invalidity before creating ROS publishers. Define a narrow adapter for message parsing, a normalized snapshot schema, time checks and an action contract. Put node dependencies in package.xml and register an entry point. Separate simulation, observation and mock execution into independently selectable paths. Add negative tests before any real backend.

1. Use the [Python proposal](19_COMPLETE_PYTHON_IMPLEMENTATION.md) as a fixture and replace expected names only with the names of your simulated fixture.
2. Add a known two-joint sign and offset conversion, then verify units and ranges offline.
3. Use two test publishers or a replay to compare order and stale data. Confirm your report updates without a command writer.
4. Add a high-level adapter only after checking manufacturer documentation, measuring target evidence and obtaining independent physical authorization.

The method applies to a different robot by changing the state and intent contract, not copying this T2 model's simulated axes.
