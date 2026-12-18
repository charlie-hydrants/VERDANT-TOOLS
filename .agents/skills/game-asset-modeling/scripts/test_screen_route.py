"""Desk checks on synthetic ledgers only. No assets or game process required."""
import copy
import json
from pathlib import Path
import unittest

from screen_route import compare, screen


class LedgerChecks(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).resolve().parents[1] / "references/route-ledger.example.json"
        self.plan = json.loads(example.read_text(encoding="utf-8"))
        self.candidate = copy.deepcopy(self.plan)
        self.fan, self.shelf, self.lip, self.descent = self.candidate["encounters"]

    def test_rock_scenery_can_hide_a_lost_crawl(self):
        self.fan["active_m"] = [[144, 148]]
        self.shelf.update(end_m=470, active_m=[[328, 467]])
        report = screen(self.candidate)
        self.assertEqual(report["recorded_active_m"], screen(self.plan)["recorded_active_m"])
        self.assertEqual(report["no_continuous_span_longer_than_vehicle"], ["stranded-bed"])
        diff = compare(self.plan, self.candidate)
        self.assertEqual(diff["shorter_than_planned"], ["stranded-bed"])
        self.assertEqual(diff["by_trial"][0]["delta_m"], -91)

    def test_unknown_and_confirmed_absence_are_distinct(self):
        self.fan["active_m"] = []
        self.shelf.update(active_m=[], inactive_reason="Only paint on flat ground")
        report = screen(self.candidate)
        self.assertEqual(report["unmeasured_encounters"], ["stranded-bed"])
        self.assertIn("jointed-shelf", report["confirmed_inactive"])
        changes = compare(self.plan, self.candidate)["by_trial"]
        self.assertIsNone(changes[0]["delta_m"])
        self.assertEqual(changes[1]["delta_m"], -48)

    def test_preserve_swale_and_do_not_double_count_overlaps(self):
        self.fan["active_m"].append([120, 150])
        self.assertEqual(screen(self.candidate)["recorded_active_m"], 331)
        self.assertFalse(compare(self.plan, self.candidate)["by_trial"][0]["intervals_changed"])
        self.fan["active_m"].append([150, 152])
        with self.assertRaisesRegex(ValueError, "declared rest"):
            screen(self.candidate)

    def test_ids_and_changed_intervals_survive_reordering(self):
        self.candidate["encounters"].reverse()
        self.shelf["id"] = "new-bank"
        self.fan["active_m"][0] = [110, 150]
        diff = compare(self.plan, self.candidate)
        self.assertEqual(diff["missing_ids"], ["jointed-shelf"])
        self.assertEqual(diff["added_ids"], ["new-bank"])
        self.assertTrue(diff["by_trial"][0]["intervals_changed"])
        self.assertEqual(diff["by_trial"][0]["delta_m"], 0)

    def test_contradictory_measurement_is_rejected(self):
        self.fan["inactive_reason"] = "No contact"
        with self.assertRaisesRegex(ValueError, "inactive_reason"):
            screen(self.candidate)


if __name__ == "__main__":
    unittest.main()
