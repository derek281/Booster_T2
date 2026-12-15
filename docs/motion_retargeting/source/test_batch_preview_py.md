# test_batch_preview.py source atlas

[Open original](../../../Booster_T2/ros2_ws/src/booster_t2_retarget/test/test_batch_preview.py)

## Source lines and scope

| Line | Source | Syntax and meaning | Enclosing scope |
| ---: | --- | --- | --- |
| 1 | """Offline integration test using the local T2 model and synthetic BVH.""" | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 2 |  | Separator | module |
| 3 | import json | Loads dependency and binds names | module |
| 4 | import os | Loads dependency and binds names | module |
| 5 | from pathlib import Path | Loads dependency and binds names | module |
| 6 | from tempfile import TemporaryDirectory | Loads dependency and binds names | module |
| 7 | from types import SimpleNamespace | Loads dependency and binds names | module |
| 8 | import unittest | Loads dependency and binds names | module |
| 9 |  | Separator | module |
| 10 | from booster_t2_retarget.batch import load_preview, run | Loads dependency and binds names | module |
| 11 |  | Separator | module |
| 12 |  | Separator | module |
| 13 | def fixture(): | Defines fixture(). Runs on invocation. | fixture |
| 14 |     def joint(name, offset, children=""): | Defines joint(name, offset, children=''). Runs on invocation. | fixture.joint |
| 15 |         return f"JOINT {name} {{ OFFSET {offset} CHANNELS 0 {children} }}" | Returns f'JOINT {name} {{ OFFSET {offset} CHANNELS 0 {children} }}' | fixture.joint |
| 16 |  | Separator | fixture |
| 17 |     arms = "".join( | Assigns from ''.join((joint(side + 'Arm', f'{sign} 0 0', joint(side + 'ForeArm', f'{sign} 0 0', joint(side + 'Hand', f'{sign} 0 0'))) for side, sign in (('Left', 1), ('Right', -1)))) | fixture |
| 18 |         joint(side + "Arm", f"{sign} 0 0", | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 19 |               joint(side + "ForeArm", f"{sign} 0 0", joint(side + "Hand", f"{sign} 0 0"))) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 20 |         for side, sign in (("Left", 1), ("Right", -1)) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 21 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 22 |     legs = "".join( | Assigns from ''.join((joint(side + 'UpLeg', f'{sign} 0 0', joint(side + 'Leg', '0 -2 0', joint(side + 'Foot', '0 -2 .2'))) for side, sign in (('Left', 1), ('Right', -1)))) | fixture |
| 23 |         joint(side + "UpLeg", f"{sign} 0 0", | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 24 |               joint(side + "Leg", "0 -2 0", joint(side + "Foot", "0 -2 .2"))) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 25 |         for side, sign in (("Left", 1), ("Right", -1)) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 26 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 27 |     chest = joint("Chest", "0 1 0", arms + joint("Head", "0 1 0")) | Assigns from joint('Chest', '0 1 0', arms + joint('Head', '0 1 0')) | fixture |
| 28 |     return ( | Returns 'HIERARCHY ROOT Hips { OFFSET 0 0 0 CHANNELS 6 Xposition Yposition Zposition Zrotation Xrotation Yrotation ' + chest + legs + ' }\nMOTION\nFrames: 2\nFrame Time: 0.033333 | fixture |
| 29 |         "HIERARCHY ROOT Hips { OFFSET 0 0 0 CHANNELS 6 Xposition Yposition Zposition " | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 30 |         "Zrotation Xrotation Yrotation " + chest + legs + " }\n" | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 31 |         "MOTION\nFrames: 2\nFrame Time: 0.0333333\n0 0 0 0 0 0\n0 0 .1 0 0 0\n" | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 32 |     ) | Continuing expression, declaration or block. Inspect adjoining lines. | fixture |
| 33 |  | Separator | module |
| 34 |  | Separator | module |
| 35 | @unittest.skipUnless(os.environ.get("BOOSTER_T2_TEST_MODEL"), "Set BOOSTER_T2_TEST_MODEL to the T2 MJCF") | Continuing expression, declaration or block. Inspect adjoining lines. | module |
| 36 | class BatchPreviewTest(unittest.TestCase): | Defines class BatchPreviewTest. | BatchPreviewTest |
| 37 |     def test_exports_reloads_and_resumes_each_mode(self): | Defines test_exports_reloads_and_resumes_each_mode(self). Runs on invocation. | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 38 |         model = Path(os.environ["BOOSTER_T2_TEST_MODEL"]) | Assigns from Path(os.environ['BOOSTER_T2_TEST_MODEL']) | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 39 |         with TemporaryDirectory() as temporary: | Continuing expression, declaration or block. Inspect adjoining lines. | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 40 |             root = Path(temporary) | Assigns from Path(temporary) | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 41 |             dataset = root / "dataset" | Assigns from root / 'dataset' | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 42 |             dataset.mkdir() | Invokes dataset.mkdir | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 43 |             (dataset / "01_walk.bvh").write_text(fixture(), encoding="utf-8") | Invokes (dataset / '01_walk.bvh').write_text | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 44 |             (dataset / "02_invalid.bvh").write_text("not a BVH", encoding="utf-8") | Invokes (dataset / '02_invalid.bvh').write_text | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 45 |             for mode, joints in (("upper", 10), ("lower", 12), ("whole", 22)): | Iterates (('upper', 10), ('lower', 12), ('whole', 22)) as (mode, joints) | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 46 |                 with self.subTest(mode=mode): | Continuing expression, declaration or block. Inspect adjoining lines. | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 47 |                     output = root / mode | Assigns from root / mode | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 48 |                     args = SimpleNamespace(dataset=dataset, model=model, output=output, category=None, | Assigns from SimpleNamespace(dataset=dataset, model=model, output=output, category=None, subject=None, mode=mode, rate=60.0, force=False) | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 49 |                                            subject=None, mode=mode, rate=60., force=False) | Continuing expression, declaration or block. Inspect adjoining lines. | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 50 |                     self.assertEqual(run(args), 1) | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 51 |                     manifest = json.loads((output / "manifest.json").read_text())["motions"] | Assigns from json.loads((output / 'manifest.json').read_text())['motions'] | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 52 |                     rows = {Path(row["source"]).stem: row for row in manifest} | Assigns from {Path(row['source']).stem: row for row in manifest} | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 53 |                     row = rows["01_walk"] | Assigns from rows['01_walk'] | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 54 |                     self.assertEqual(row["status"], "success", row) | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 55 |                     self.assertEqual(rows["02_invalid"]["status"], "invalid") | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 56 |                     artifact = output / row["output"] | Assigns from output / row['output'] | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 57 |                     _, motion = load_preview(artifact, model, mode) | Assigns from load_preview(artifact, model, mode) | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 58 |                     self.assertEqual(motion.positions.shape, (3, joints)) | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 59 |                     modified_at = artifact.stat().st_mtime_ns | Assigns from artifact.stat().st_mtime_ns | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 60 |                     self.assertEqual(run(args), 1) | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
| 61 |                     self.assertEqual(artifact.stat().st_mtime_ns, modified_at) | Invokes self.assertEqual | BatchPreviewTest.test_exports_reloads_and_resumes_each_mode |
