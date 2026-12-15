# test_mock_audit.py

**Proposed example**

Path: proposed/test_mock_audit.py

[Full proposal and design notes](../23_MOCK_SDK_TESTING_GUIDE.md)

## Original lines

```python
   1  import unittest
   2  from booster_t2_sim2real.mock_audit import Audit
   3  
   4  
   5  class AuditTests(unittest.TestCase):
   6      def setUp(self):
   7          self.audit = Audit(("hip", "knee"))
   8          self.epoch = self.audit.reconnect()
   9  
  10      def observe(self, stamp=1_000, now=1_001, positions=(.2, -.1)):
  11          return self.audit.observe(self.epoch, stamp, ("knee", "hip"), positions, now)
  12  
  13      def authorized(self):
  14          self.assertTrue(self.observe())
  15          self.assertTrue(self.audit.authorize_mock(1_001))
  16  
  17      def test_records_and_reorders(self):
  18          self.authorized()
  19          self.assertEqual(self.audit.sample.positions, (-.1, .2))
  20          self.assertEqual(self.audit.submit((.1, 0., .2), 1001, 1002), "recorded in mock")
  21          self.assertEqual(list(self.audit.backend.accepted), [(.1, 0., .2)])
  22  
  23      def test_unauthorized(self):
  24          self.assertTrue(self.observe())
  25          self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "not authorized or stale")
  26          self.assertFalse(self.audit.backend.accepted)
  27  
  28      def test_missing_joint(self):
  29          self.assertFalse(self.audit.observe(self.epoch, 1000, ("hip",), (0.,), 1001))
  30          self.assertFalse(self.audit.backend.connected)
  31  
  32      def test_stale_state(self):
  33          self.authorized()
  34          now = 250_001_001
  35          self.assertEqual(self.audit.submit((.1, 0., 0.), now, now), "not authorized or stale")
  36  
  37      def test_future_action(self):
  38          self.authorized()
  39          self.assertEqual(self.audit.submit((.1, 0., 0.), 1003, 1002), "not authorized or stale")
  40  
  41      def test_nonfinite_or_outside_limit(self):
  42          for request in ((float("nan"), 0., 0.), (.16, 0., 0.)):
  43              with self.subTest(request=request):
  44                  self.audit.reconnect()
  45                  self.epoch = self.audit.epoch
  46                  self.authorized()
  47                  self.assertEqual(self.audit.submit(request, 1001, 1002), "invalid candidate")
  48  
  49      def test_rejection_and_reconnect(self):
  50          self.authorized()
  51          self.audit.backend.fail_next = True
  52          self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "mock backend rejected")
  53          old = self.epoch
  54          self.epoch = self.audit.reconnect()
  55          self.assertFalse(self.audit.observe(old, 1000, ("hip", "knee"), (0., 0.), 1001))
  56          self.assertFalse(self.audit.authorized)
  57          self.assertTrue(self.observe())
  58          self.assertFalse(self.audit.authorized)
  59  
  60  
  61  if __name__ == "__main__":
  62      unittest.main()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | import unittest | Import | Loads the module and binds names via import unittest | — | Module dependency | Module / file scope |
| 2 | from booster_t2_sim2real.mock_audit import Audit | Import | Loads the module and binds names via from booster_t2_sim2real.mock_audit import Audit | — | Module dependency | Module / file scope |
| 3 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 4 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 5 | class AuditTests(unittest.TestCase): | Class declaration | Defines AuditTests and its scoped state/handlers | — | unittest.TestCase | AuditTests |
| 6 |     def setUp(self): | Function declaration | Defines setUp(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.setUp |
| 7 |         self.audit = Audit(("hip", "knee")) | Assignment | Updates self.audit using Audit(('hip', 'knee')) | — | Audit | AuditTests.setUp |
| 8 |         self.epoch = self.audit.reconnect() | Assignment | Updates self.epoch using self.audit.reconnect() | — | self.audit.reconnect | AuditTests.setUp |
| 9 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 10 |     def observe(self, stamp=1_000, now=1_001, positions=(.2, -.1)): | Function declaration | Defines observe(self, stamp=1000, now=1001, positions=(0.2, -0.1)); body runs on invocation | — | Caller or registered executor callback | AuditTests.observe |
| 11 |         return self.audit.observe(self.epoch, stamp, ("knee", "hip"), positions, now) | Return | Exits with self.audit.observe(self.epoch, stamp, ('knee', 'hip'), positions, now) | — | Calling function or service transport | AuditTests.observe |
| 12 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 13 |     def authorized(self): | Function declaration | Defines authorized(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.authorized |
| 14 |         self.assertTrue(self.observe()) | API call | Invokes self.assertTrue with self.observe() | — | self.assertTrue | AuditTests.authorized |
| 15 |         self.assertTrue(self.audit.authorize_mock(1_001)) | API call | Invokes self.assertTrue with self.audit.authorize_mock(1001) | — | self.assertTrue | AuditTests.authorized |
| 16 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 17 |     def test_records_and_reorders(self): | Function declaration | Defines test_records_and_reorders(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_records_and_reorders |
| 18 |         self.authorized() | API call | Invokes self.authorized with the configured arguments | — | self.authorized | AuditTests.test_records_and_reorders |
| 19 |         self.assertEqual(self.audit.sample.positions, (-.1, .2)) | API call | Invokes self.assertEqual with self.audit.sample.positions, (-0.1, 0.2) | — | self.assertEqual | AuditTests.test_records_and_reorders |
| 20 |         self.assertEqual(self.audit.submit((.1, 0., .2), 1001, 1002), "recorded in mock") | API call | Invokes self.assertEqual with self.audit.submit((0.1, 0.0, 0.2), 1001, 1002), 'recorded in mock' | — | self.assertEqual | AuditTests.test_records_and_reorders |
| 21 |         self.assertEqual(list(self.audit.backend.accepted), [(.1, 0., .2)]) | API call | Invokes self.assertEqual with list(self.audit.backend.accepted), [(0.1, 0.0, 0.2)] | — | self.assertEqual | AuditTests.test_records_and_reorders |
| 22 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 23 |     def test_unauthorized(self): | Function declaration | Defines test_unauthorized(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_unauthorized |
| 24 |         self.assertTrue(self.observe()) | API call | Invokes self.assertTrue with self.observe() | — | self.assertTrue | AuditTests.test_unauthorized |
| 25 |         self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "not authorized or stale") | API call | Invokes self.assertEqual with self.audit.submit((0.1, 0.0, 0.0), 1001, 1002), 'not authorized or stale' | — | self.assertEqual | AuditTests.test_unauthorized |
| 26 |         self.assertFalse(self.audit.backend.accepted) | API call | Invokes self.assertFalse with self.audit.backend.accepted | — | self.assertFalse | AuditTests.test_unauthorized |
| 27 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 28 |     def test_missing_joint(self): | Function declaration | Defines test_missing_joint(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_missing_joint |
| 29 |         self.assertFalse(self.audit.observe(self.epoch, 1000, ("hip",), (0.,), 1001)) | API call | Invokes self.assertFalse with self.audit.observe(self.epoch, 1000, ('hip',), (0.0,), 1001) | — | self.assertFalse | AuditTests.test_missing_joint |
| 30 |         self.assertFalse(self.audit.backend.connected) | API call | Invokes self.assertFalse with self.audit.backend.connected | — | self.assertFalse | AuditTests.test_missing_joint |
| 31 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 32 |     def test_stale_state(self): | Function declaration | Defines test_stale_state(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_stale_state |
| 33 |         self.authorized() | API call | Invokes self.authorized with the configured arguments | — | self.authorized | AuditTests.test_stale_state |
| 34 |         now = 250_001_001 | Assignment | Updates now using 250001001 | — | Enclosing state | AuditTests.test_stale_state |
| 35 |         self.assertEqual(self.audit.submit((.1, 0., 0.), now, now), "not authorized or stale") | API call | Invokes self.assertEqual with self.audit.submit((0.1, 0.0, 0.0), now, now), 'not authorized or stale' | — | self.assertEqual | AuditTests.test_stale_state |
| 36 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 37 |     def test_future_action(self): | Function declaration | Defines test_future_action(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_future_action |
| 38 |         self.authorized() | API call | Invokes self.authorized with the configured arguments | — | self.authorized | AuditTests.test_future_action |
| 39 |         self.assertEqual(self.audit.submit((.1, 0., 0.), 1003, 1002), "not authorized or stale") | API call | Invokes self.assertEqual with self.audit.submit((0.1, 0.0, 0.0), 1003, 1002), 'not authorized or stale' | — | self.assertEqual | AuditTests.test_future_action |
| 40 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 41 |     def test_nonfinite_or_outside_limit(self): | Function declaration | Defines test_nonfinite_or_outside_limit(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_nonfinite_or_outside_limit |
| 42 |         for request in ((float("nan"), 0., 0.), (.16, 0., 0.)): | Iteration | Binds request from ((float('nan'), 0.0, 0.0), (0.16, 0.0, 0.0)) | Ordered iteration | Loop body | AuditTests.test_nonfinite_or_outside_limit |
| 43 |             with self.subTest(request=request): | Statement or continuation | Contributes with self.subTest(request=request): to the enclosing expression or block | — | Adjacent lines | AuditTests.test_nonfinite_or_outside_limit |
| 44 |                 self.audit.reconnect() | API call | Invokes self.audit.reconnect with the configured arguments | — | self.audit.reconnect | AuditTests.test_nonfinite_or_outside_limit |
| 45 |                 self.epoch = self.audit.epoch | Assignment | Updates self.epoch using self.audit.epoch | — | Enclosing state | AuditTests.test_nonfinite_or_outside_limit |
| 46 |                 self.authorized() | API call | Invokes self.authorized with the configured arguments | — | self.authorized | AuditTests.test_nonfinite_or_outside_limit |
| 47 |                 self.assertEqual(self.audit.submit(request, 1001, 1002), "invalid candidate") | API call | Invokes self.assertEqual with self.audit.submit(request, 1001, 1002), 'invalid candidate' | — | self.assertEqual | AuditTests.test_nonfinite_or_outside_limit |
| 48 |  | Blank line | Separates adjoining blocks | — | — | AuditTests |
| 49 |     def test_rejection_and_reconnect(self): | Function declaration | Defines test_rejection_and_reconnect(self); body runs on invocation | — | Caller or registered executor callback | AuditTests.test_rejection_and_reconnect |
| 50 |         self.authorized() | API call | Invokes self.authorized with the configured arguments | — | self.authorized | AuditTests.test_rejection_and_reconnect |
| 51 |         self.audit.backend.fail_next = True | Assignment | Updates self.audit.backend.fail_next using True | — | Enclosing state | AuditTests.test_rejection_and_reconnect |
| 52 |         self.assertEqual(self.audit.submit((.1, 0., 0.), 1001, 1002), "mock backend rejected") | API call | Invokes self.assertEqual with self.audit.submit((0.1, 0.0, 0.0), 1001, 1002), 'mock backend rejected' | — | self.assertEqual | AuditTests.test_rejection_and_reconnect |
| 53 |         old = self.epoch | Assignment | Updates old using self.epoch | — | Enclosing state | AuditTests.test_rejection_and_reconnect |
| 54 |         self.epoch = self.audit.reconnect() | Assignment | Updates self.epoch using self.audit.reconnect() | — | self.audit.reconnect | AuditTests.test_rejection_and_reconnect |
| 55 |         self.assertFalse(self.audit.observe(old, 1000, ("hip", "knee"), (0., 0.), 1001)) | API call | Invokes self.assertFalse with self.audit.observe(old, 1000, ('hip', 'knee'), (0.0, 0.0), 1001) | — | self.assertFalse | AuditTests.test_rejection_and_reconnect |
| 56 |         self.assertFalse(self.audit.authorized) | API call | Invokes self.assertFalse with self.audit.authorized | — | self.assertFalse | AuditTests.test_rejection_and_reconnect |
| 57 |         self.assertTrue(self.observe()) | API call | Invokes self.assertTrue with self.observe() | — | self.assertTrue | AuditTests.test_rejection_and_reconnect |
| 58 |         self.assertFalse(self.audit.authorized) | API call | Invokes self.assertFalse with self.audit.authorized | — | self.assertFalse | AuditTests.test_rejection_and_reconnect |
| 59 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 60 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 61 | if __name__ == "__main__": | Condition or loop | Evaluates __name__ == '__main__' before executing the block | Predicate / bound test | Guarded body | Module / file scope |
| 62 |     unittest.main() | API call | Invokes unittest.main with the configured arguments | — | unittest.main | Module / file scope |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| AuditTests | 5 | unittest.TestCase | Audit, self.audit.reconnect, self.audit.observe, self.assertTrue, self.authorized, self.assertEqual, self.assertFalse, self.observe, self.audit.authorize_mock, self.audit.submit, list, float |
| setUp | 6 | self | Audit, self.audit.reconnect |
| observe | 10 | self, stamp=1000, now=1001, positions=(0.2, -0.1) | self.audit.observe |
| authorized | 13 | self | self.assertTrue, self.observe, self.audit.authorize_mock |
| test_records_and_reorders | 17 | self | self.authorized, self.assertEqual, self.audit.submit, list |
| test_unauthorized | 23 | self | self.assertTrue, self.assertEqual, self.assertFalse, self.observe, self.audit.submit |
| test_missing_joint | 28 | self | self.assertFalse, self.audit.observe |
| test_stale_state | 32 | self | self.authorized, self.assertEqual, self.audit.submit |
| test_future_action | 37 | self | self.authorized, self.assertEqual, self.audit.submit |
| test_nonfinite_or_outside_limit | 41 | self | float, self.subTest, self.audit.reconnect, self.authorized, self.assertEqual, self.audit.submit |
| test_rejection_and_reconnect | 49 | self | self.authorized, self.assertEqual, self.audit.reconnect, self.assertFalse, self.assertTrue, self.audit.submit, self.audit.observe, self.observe |
