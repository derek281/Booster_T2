"""Offline integration test using the local T2 model and synthetic BVH."""

import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

from booster_t2_retarget.batch import load_preview, run


def fixture():
    def joint(name, offset, children=""):
        return f"JOINT {name} {{ OFFSET {offset} CHANNELS 0 {children} }}"

    arms = "".join(
        joint(side + "Arm", f"{sign} 0 0",
              joint(side + "ForeArm", f"{sign} 0 0", joint(side + "Hand", f"{sign} 0 0")))
        for side, sign in (("Left", 1), ("Right", -1))
    )
    legs = "".join(
        joint(side + "UpLeg", f"{sign} 0 0",
              joint(side + "Leg", "0 -2 0", joint(side + "Foot", "0 -2 .2")))
        for side, sign in (("Left", 1), ("Right", -1))
    )
    chest = joint("Chest", "0 1 0", arms + joint("Head", "0 1 0"))
    return (
        "HIERARCHY ROOT Hips { OFFSET 0 0 0 CHANNELS 6 Xposition Yposition Zposition "
        "Zrotation Xrotation Yrotation " + chest + legs + " }\n"
        "MOTION\nFrames: 2\nFrame Time: 0.0333333\n0 0 0 0 0 0\n0 0 .1 0 0 0\n"
    )


@unittest.skipUnless(os.environ.get("BOOSTER_T2_TEST_MODEL"), "Set BOOSTER_T2_TEST_MODEL to the T2 MJCF")
class BatchPreviewTest(unittest.TestCase):
    def test_exports_reloads_and_resumes_each_mode(self):
        model = Path(os.environ["BOOSTER_T2_TEST_MODEL"])
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            dataset = root / "dataset"
            dataset.mkdir()
            (dataset / "01_walk.bvh").write_text(fixture(), encoding="utf-8")
            (dataset / "02_invalid.bvh").write_text("not a BVH", encoding="utf-8")
            for mode, joints in (("upper", 10), ("lower", 12), ("whole", 22)):
                with self.subTest(mode=mode):
                    output = root / mode
                    args = SimpleNamespace(dataset=dataset, model=model, output=output, category=None,
                                           subject=None, mode=mode, rate=60., force=False)
                    self.assertEqual(run(args), 1)
                    manifest = json.loads((output / "manifest.json").read_text())["motions"]
                    rows = {Path(row["source"]).stem: row for row in manifest}
                    row = rows["01_walk"]
                    self.assertEqual(row["status"], "success", row)
                    self.assertEqual(rows["02_invalid"]["status"], "invalid")
                    artifact = output / row["output"]
                    _, motion = load_preview(artifact, model, mode)
                    self.assertEqual(motion.positions.shape, (3, joints))
                    modified_at = artifact.stat().st_mtime_ns
                    self.assertEqual(run(args), 1)
                    self.assertEqual(artifact.stat().st_mtime_ns, modified_at)
