"""Verification des corrections de classe et des exclusions obligatoires."""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from fix_weight_classes import corrected_class


class ClassCorrectionTests(unittest.TestCase):
    def test_only_class_digits_change_with_the_rule_of_the_file(self):
        value = "55.1 lbs. / 25 kg (Weight Class 2)"
        self.assertEqual(corrected_class(value, "displayed_lb", "raw", ">"),
                         ("55.1 lbs. / 25 kg (Weight Class 3)", "class"))
        self.assertEqual(corrected_class("24.3 lbs / 11 kg (Weight Class 2)", "displayed_kg", "raw", ">="),
                         ("24.3 lbs / 11 kg (Weight Class 2)", "unchanged"))
        for value in ("? / ? (Weight Class 3)", "0.7 lbs / ? kg (Weight Class 3)"):
            self.assertEqual(corrected_class(value, "displayed_lb", "raw", ">"), (value, "unknown_preserved"))
        value = "3.5 kg to 15 kg (Weight Class 2)"
        self.assertEqual(corrected_class(value, "displayed_kg", "raw", ">="), (value, "range_preserved"))

    def test_apply_never_reads_or_writes_minified_or_9g(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            dex = root / "dex"
            dex.mkdir()
            entry = {"Species": "Example", "Other Information": {"Size Information": {
                "Height": "?", "Weight": "55.1 lbs. / 25 kg (Weight Class 2)"}}}
            text = json.dumps([entry], ensure_ascii=False, indent=2).replace("\n", "\r\n") + "\r\n"
            ordinary = dex / "pokedex_core.json"
            ordinary.write_bytes(text.encode())
            protected = [dex / "pokedex_9g.json", dex / "pokedex_core.min.json", dex / "pokedex_9g.min.json"]
            for path in protected:
                path.write_bytes(b"not even valid JSON: must never be read")
            rules = root / "rules.csv"
            with rules.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=["file", "source", "rounding", "operator", "rule"])
                writer.writeheader()
                writer.writerow(dict(file=ordinary.name, source="displayed_lb", rounding="raw", operator=">", rule="lbs >"))
            report = root / "changes.csv"
            subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("fix_weight_classes.py")),
                            "--pokedex-dir", str(dex), "--rules", str(rules), "--report", str(report), "--apply"],
                           check=True, capture_output=True)
            self.assertEqual(ordinary.read_bytes(), text.replace("Weight Class 2", "Weight Class 3").encode())
            for path in protected:
                self.assertEqual(path.read_bytes(), b"not even valid JSON: must never be read")


if __name__ == "__main__":
    unittest.main()
