"""Verification des conversions et du rapport des differences, sans reseau."""

import csv
from decimal import Decimal
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from compare_height_weight import compare
from fix_weights import corrected_weight, format_weight, plan_file


class UnitComparisonTests(unittest.TestCase):
    def test_equivalent_units_and_rounding(self):
        cases = [
            ("Height", "2' 4\" / 0.7m (Small)", ".7"),
            ("Height", "70 cm / 700 mm", ".7"),
            ("Height", "2 ft 4 in", ".7"),
            ("Height", "2\u2032 4\u2033 / 0,7m", ".7"),
            ("Height", "1' 8\" / 0.51m (Small)", ".5"),
            ("Height", "4' 8\" / 1.4m (Medium)", "1.4"),
            ("Weight", "15.2 lbs / 6.9 kg (Weight Class 1)", "6.9"),
            ("Weight", "6900g / 6,9kg", "6.9"),
            ("Weight", "1 oz", ".028349523125"),
            ("Weight", "105.8 lbs / 48k g (3)", "48"),
            ("Weight", "407.8 lbs / 185 kg (Weight Class 5)", "185"),
        ]
        for field, local, expected in cases:
            with self.subTest(local=local):
                self.assertEqual(compare(local, field, Decimal(expected)), ("match", []))

    def test_ranges(self):
        self.assertEqual(compare('1\' 00" to 2\' 07" / 0.3m to 0.8m (Small)', "Height", Decimal(".4")), ("match", []))
        self.assertEqual(compare("3.5 kg (1) to 15 kg (Weight Class 2)", "Weight", Decimal("5")), ("match", []))
        self.assertEqual(compare("0.3m to 0.8m", "Height", Decimal("1.2")), ("difference", ["m"]))

    def test_actual_differences_in_either_representation(self):
        cases = [
            ("Height", '0\' 4" / 0.1m', ".3", ["in", "m"]),
            ("Height", '2\' 4" / 0.1m', ".7", ["m"]),
            ("Height", '5\' 8" / 1.4m', "1.4", ["in"]),
            ("Height", '9\' 0" / 2.8m', "2.8", ["in"]),
            ("Weight", "9.7 lbs / 4.4 kg", "10.5", ["lb", "kg"]),
            ("Weight", "94.5 kg", "94.6", ["kg"]),
        ]
        for field, local, expected, units in cases:
            with self.subTest(local=local):
                self.assertEqual(compare(local, field, Decimal(expected)), ("difference", units))

    def test_unknowns_and_classes_are_not_measurements(self):
        for local in (None, "? / ? (Weight Class 3)", "(Weight Class 6)", "42", "-3 kg"):
            with self.subTest(local=local):
                self.assertEqual(compare(local, "Weight", Decimal("3")), ("uncomparable", []))


class ReportTests(unittest.TestCase):
    def test_only_differences_grouped_and_no_minified_file_read(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            dex = root / "dex"
            dex.mkdir()
            entries = [
                {"Species": "Rotom", "Form": "Heat Form", "Other Information": {
                    "Size Information": {"Height": "0.3m", "Weight": "9.9 kg"}}},
                {"Species": "Rotom", "Form": "Normal Form", "Other Information": {
                    "Size Information": {"Height": "0.3m", "Weight": "0.3 kg"}}},
                {"Species": "Fakemon"},
            ]
            for filename in ("pokedex_a.json", "pokedex_b.json"):
                (dex / filename).write_text(json.dumps(entries), encoding="utf-8")
            (dex / "pokedex_a.min.json").write_text("invalid json", encoding="utf-8")
            mapping = root / "mapping.csv"
            mapping.write_text("species,othername\nRotom Heat Form,rotom-heat\nRotom Normal Form,rotom\n", encoding="utf-8")
            source = root / "pokemon.csv"
            source.write_text("identifier,height,weight\nrotom-heat,3,3\nrotom,3,3\n", encoding="utf-8")
            output = root / "report"
            subprocess.run([
                sys.executable, str(Path(__file__).with_name("compare_height_weight.py")),
                "--pokedex-dir", str(dex), "--source", str(source), "--mapping", str(mapping),
                "--output-dir", str(output),
            ], cwd=root, check=True, capture_output=True)
            with (output / "differences.csv").open(encoding="utf-8-sig", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["pokeapi_name"], "rotom-heat")
            self.assertEqual(rows[0]["different_fields"], "Weight [kg]")
            self.assertEqual(rows[0]["locations"], "pokedex_a.json#0; pokedex_b.json#0")
            summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["file_count"], 2)
            self.assertFalse(summary["includes_minified"])
            self.assertEqual(summary["different_pokemon_count"], 1)
            self.assertEqual(summary["totals"]["missing_mapping"], 2)


class WeightCorrectionTests(unittest.TestCase):
    def test_classes_are_preserved_even_if_they_disagree_with_weight(self):
        for label in ("Weight Class 1", "Weight Class 3", "Weight Class 7", "3"):
            with self.subTest(label=label):
                original = f"418.9 lbs / 190 kg ({label})"
                self.assertEqual(corrected_weight(original, Decimal("215")),
                                 (f"474.0 lbs / 215 kg ({label})", "weight"))
        self.assertEqual(corrected_weight("190 kg", Decimal("215")), ("474.0 lbs / 215 kg", "weight"))
        with self.assertRaises(ValueError):
            format_weight(Decimal("-1"))

    def test_weight_corrections_are_idempotent_and_keep_decimal_precision(self):
        self.assertEqual(format_weight(Decimal("215")), "474.0 lbs / 215 kg")
        self.assertEqual(format_weight(Decimal("11.2")), "24.7 lbs / 11.2 kg")
        corrected, reason = corrected_weight("418.9 lbs / 190 kg (Weight Class 5)", Decimal("215"))
        self.assertEqual(reason, "weight")
        self.assertEqual(corrected_weight(corrected, Decimal("215")), (corrected, "unchanged"))
        self.assertEqual(corrected_weight("25.4 lbs. / 11.5 kg (Weight Class 2)", Decimal("11.5")),
                         ("25.4 lbs. / 11.5 kg (Weight Class 2)", "unchanged"))

    def test_unknown_values_are_preserved_even_if_one_unit_is_known(self):
        for value in ("? / ? (Weight Class 3)", "? lbs / 0.3 kg (Weight Class 3)",
                      "0.7 lbs / ? kg (Weight Class 3)", "?"):
            with self.subTest(value=value):
                self.assertEqual(corrected_weight(value, Decimal(".3")), (value, "unknown_preserved"))

    def test_multisize_range_is_preserved(self):
        value = "7.7 lbs. to 33.1 lbs / 3.5 kg (1) to 15 kg (Weight Class 2)"
        self.assertEqual(corrected_weight(value, Decimal("5")), (value, "range_preserved"))

    def test_plan_changes_only_weight_tokens_and_preserves_format(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            path = root / "pokedex_test.json"
            text = '[\r\n {"Species":"Rotom", "Form":"Heat Form", "Other Information": {"Size Information": {"Height":"?", "Weight": "1 kg (Weight Class 3)"}}}\r\n]\r\n'
            path.write_bytes(b"\xef\xbb\xbf" + text.encode())
            before, after, changes, counts = plan_file(
                path, {"rotom heat form": "rotom-heat"},
                {"rotom-heat": {"weight": Decimal(".3")}}, root,
            )
            self.assertEqual(path.read_bytes(), before)  # Simulation sans ecriture.
            self.assertEqual(after, before.replace(b"1 kg (Weight Class 3)", b"0.7 lbs / 0.3 kg (Weight Class 3)"))
            self.assertEqual(changes[0]["form"], "Heat Form")
            self.assertEqual(counts["weight"], 1)


if __name__ == "__main__":
    unittest.main()
