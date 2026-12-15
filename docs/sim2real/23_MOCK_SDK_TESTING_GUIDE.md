# Mock SDK testing guide

The local MockBackend is a stateful fixture, not a Booster SDK binding. It captures bounded commands, can reject one request, and represents disconnect/reconnect. The code below can be saved as proposed `test/test_mock_audit.py` only after authorizing implementation. Test data uses example radians and integer nanoseconds.

```python
import unittest
from booster_t2_sim2real.mock_audit import Audit


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.audit = Audit(("hip", "knee"))
        self.epoch = self.audit.reconnect()

    def observe(self, stamp=1_000, now=1_001, positions=(.2, -.1)):
        return self.audit.observe(self.epoch, stamp, ("knee", "hip"), positions, now)

    def authorized(self):
        self.assertTrue(self.observe())
        self.assertTrue(self.audit.authorize_mock(1_001))

    def test_records_and_reorders(self):
        self.authorized()
        self.assertEqual(self.audit.sample.positions, (-.1, .2))
        self.assertEqual(self.audit.submit((.1, 0., .2), 1001, 1002), "recorded in mock")
        self.assertEqual(list(self.audit.backend.accepted), [(.1, 0., .2)])

    def test_unauthorized(self):
        self.assertTrue(self.observe())
        self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "not authorized or stale")
        self.assertFalse(self.audit.backend.accepted)

    def test_missing_joint(self):
        self.assertFalse(self.audit.observe(self.epoch, 1000, ("hip",), (0.,), 1001))
        self.assertFalse(self.audit.backend.connected)

    def test_stale_state(self):
        self.authorized()
        now = 250_001_001
        self.assertEqual(self.audit.submit((.1, 0., 0.), now, now), "not authorized or stale")

    def test_future_action(self):
        self.authorized()
        self.assertEqual(self.audit.submit((.1, 0., 0.), 1003, 1002), "not authorized or stale")

    def test_nonfinite_or_outside_limit(self):
        for request in ((float("nan"), 0., 0.), (.16, 0., 0.)):
            with self.subTest(request=request):
                self.audit.reconnect()
                self.epoch = self.audit.epoch
                self.authorized()
                self.assertEqual(self.audit.submit(request, 1001, 1002), "invalid candidate")

    def test_rejection_and_reconnect(self):
        self.authorized()
        self.audit.backend.fail_next = True
        self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "mock backend rejected")
        old = self.epoch
        self.epoch = self.audit.reconnect()
        self.assertFalse(self.audit.observe(old, 1000, ("hip", "knee"), (0., 0.), 1001))
        self.assertFalse(self.audit.authorized)
        self.assertTrue(self.observe())
        self.assertFalse(self.audit.authorized)


if __name__ == "__main__":
    unittest.main()
```

The normal fixture reverses the input names and expects the recorded state in configured order. The negative cases isolate absent permission, absent joints, stale/future timestamps, numeric and velocity validation, mock backend failure and old-generation feedback. Expected output is seven successful pure Python tests, with one test containing two subcases. The ROS wrapper adds separate integration tests for QoS, a paused clock, duplicate endpoints, fixture source identity and shutdown. Run those only in an isolated simulator domain with no hardware bridge.
