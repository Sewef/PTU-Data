"""Tests des hypotheses et de la reconstitution historique, hors reseau."""

import csv
from decimal import Decimal
import json
from pathlib import Path
import tempfile
import unittest

from analyze_weight_classes import POUND, analyze, collect, file_analysis, predicted_class


class HypothesisTests(unittest.TestCase):
    def test_files_with_same_basename_are_separate_and_rules_use_original_weights(self):
        def case(file, snapshot, kg, lb, wc):
            kg, lb = Decimal(kg), Decimal(lb)
            return dict(snapshot=snapshot, scope="canonical", species="Example", form="",
                        raw=f"{lb} lbs / {kg} kg (Weight Class {wc})", actual_class=wc,
                        values={"displayed_lb": lb, "displayed_kg": kg, "kg_to_lb": kg / POUND},
                        locations=[file])
        cases = [
            case("core/pokedex_test.json", "original", "11", "24.3", 1),
            case("core/pokedex_test.json", "current", "11", "25.4", 1),
            case("community/pokedex_test.json", "original", "11", "24.3", 2),
            case("community/pokedex_test.json", "current", "11", "24.3", 2),
        ]
        summaries, _, exceptions = file_analysis(cases)
        by_file = {row["file"]: row for row in summaries}
        self.assertEqual(len(by_file), 2)
        self.assertEqual(by_file["core/pokedex_test.json"]["source"], "displayed_lb")
        self.assertEqual(by_file["core/pokedex_test.json"]["original_errors"], 0)
        self.assertEqual(by_file["core/pokedex_test.json"]["current_errors"], 1)
        self.assertEqual(by_file["community/pokedex_test.json"]["source"], "displayed_kg")
        self.assertEqual(by_file["community/pokedex_test.json"]["current_errors"], 0)
        self.assertEqual(len(exceptions), 1)
        self.assertEqual(exceptions[0]["file"], "core/pokedex_test.json")

    def test_rounding_changes_the_prediction_near_boundaries(self):
        for pounds, raw, rounded in (("25.4", 2, 1), ("55.1", 3, 2), ("110.2", 4, 3)):
            self.assertEqual(predicted_class(Decimal(pounds), "displayed_lb", "raw", ">"), raw)
            self.assertEqual(predicted_class(Decimal(pounds), "displayed_lb", "nearest_half_up", ">"), rounded)

    def test_half_and_strict_thresholds_are_explicit(self):
        self.assertEqual(predicted_class(Decimal("25.5"), "displayed_lb", "nearest_half_up", ">"), 2)
        self.assertEqual(predicted_class(Decimal("25"), "displayed_lb", "raw", ">"), 1)
        self.assertEqual(predicted_class(Decimal("25"), "displayed_lb", "raw", ">="), 2)

    def test_history_deduplication_exclusions_and_read_only(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            entry = {"Species": "Example", "Other Information": {"Size Information": {
                "Weight": "474.0 lbs / 215 kg (Weight Class 5)"}}}
            unknown = {"Species": "Unknown", "Other Information": {"Size Information": {
                "Weight": "? / ? (Weight Class 3)"}}}
            ranges = {"Species": "Range", "Other Information": {"Size Information": {
                "Weight": "3.5 kg to 15 kg (Weight Class 2)"}}}
            path = root / "pokedex_test.json"
            path.write_text(json.dumps([entry, unknown, ranges]), encoding="utf-8")
            before = path.read_bytes()
            (root / "pokedex_test.min.json").write_text("invalid JSON", encoding="utf-8")
            changes = root / "changes.csv"
            with changes.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=["file", "species", "form", "before", "after"])
                writer.writeheader()
                writer.writerow(dict(file=path.name, species="Example", form="", before="418.9 lbs / 190 kg (Weight Class 5)", after=entry["Other Information"]["Size Information"]["Weight"]))
            cases, exclusions, stale, reconstructed = collect(root, changes, {}, {})
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual(len(cases), 2)
            self.assertEqual(reconstructed, 1)
            self.assertEqual(stale, [])
            self.assertEqual(exclusions["current/canonical/unknown"], 1)
            self.assertEqual(exclusions["current/canonical/range"], 1)
            ranking, exceptions, _, _ = analyze(cases)
            self.assertEqual([(r["snapshot"], r["actual_class"], r["pounds_raw_class"]) for r in exceptions], [("current", 5, 6)])
            self.assertTrue(ranking)


if __name__ == "__main__":
    unittest.main()
