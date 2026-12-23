"""Verification de l'extraction Markdown et de l'injection des poids 9G."""

import json
from pathlib import Path
import tempfile
import unittest

from import_gen9_weights_from_markdown import extract, plan_file


def block(name, weight):
    return f"## **{name}** {{#anchor}}\n\n| image |\n\n**Base Stats**\n\n**Other Information**\n\n| Size: | 1m | {weight} |\n"


class MarkdownImportTests(unittest.TestCase):
    def test_aliases_forms_decimal_comma_and_vertical_tab(self):
        text = block("7Pawmi", "5,5 lbs / 2.5 kg\v(Weight Class 1\\)")
        text += block("Paldean Tauros Blaze Breed", "187.4 lbs / 85.0 kg\v(Weight Class 5\\)")
        text += block("0Ursaluna (Bloodmoon)", "727.5 lbs / 333 kg\v(Weight Class 6\\)")
        records = extract(text)
        self.assertEqual(len(records), 3)
        self.assertEqual(records["pawmi"]["weight"], "5.5 lbs / 2.5 kg (Weight Class 1)")
        self.assertEqual(records["tauros blaze breed"]["weight"], "187.4 lbs / 85.0 kg (Weight Class 5)")
        self.assertEqual(records["ursaluna (bloodmoon)"]["source_heading"], "0Ursaluna (Bloodmoon)")

    def test_duplicate_source_name_is_rejected(self):
        text = block("Example", "1 lbs / 1 kg (Weight Class 1)")
        with self.assertRaises(ValueError):
            extract(text + text)

    def test_plan_changes_only_weight_and_uses_document_class(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            path = root / "pokedex_9g.json"
            entries = [
                {"Species": "Tauros", "Form": "Blaze Breed", "Other Information": {
                    "Size Information": {"Height": "?", "Weight": "187.4 lbs / 85.0 kg (Weight Class 4)"}}},
                {"Species": "Unknown", "Other Information": {
                    "Size Information": {"Height": "1m", "Weight": "? / ? (Weight Class 3)"}}},
            ]
            raw = b"\xef\xbb\xbf" + (json.dumps(entries, indent=2).replace("\n", "\r\n") + "\r\n").encode()
            path.write_bytes(raw)
            source = extract(block("Paldean Tauros Blaze Breed", "187.4 lbs / 85.0 kg (Weight Class 5)")
                             + block("Unknown", "1 lbs / 1 kg (Weight Class 1)"))
            before, after, changes = plan_file(path, root, source)
            self.assertEqual(before, raw)
            self.assertEqual(path.read_bytes(), raw)
            self.assertEqual(after, raw.replace(b"85.0 kg (Weight Class 4)", b"85.0 kg (Weight Class 5)"))
            self.assertEqual(len(changes), 1)

    def test_equivalent_presentation_is_unchanged_and_missing_match_fails(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            path = root / "pokedex_9g.json"
            entries = [{"Species": "Example", "Other Information": {"Size Information": {
                "Height": "1m", "Weight": "1.0 lbs. / 1.0 kg (Weight Class 1)"}}}]
            path.write_text(json.dumps(entries), encoding="utf-8")
            source = extract(block("Example", "1 lbs / 1 kg (Weight Class 1)"))
            before, after, changes = plan_file(path, root, source)
            self.assertEqual(after, before)
            self.assertEqual(changes, [])
            with self.assertRaises(ValueError):
                plan_file(path, root, extract(block("Other", "1 lbs / 1 kg (Weight Class 1)")))
            self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
