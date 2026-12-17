import json
import tempfile
import unittest
from pathlib import Path

from generate_changelog import (
    MISSING, SECTIONS, build_report, compare_entries, entries, field_changes, source_paths,
)


SITE = Path(__file__).resolve().parents[2] / "ptu"


class DiffTests(unittest.TestCase):
    def test_added_removed_and_nested_modified_fields(self):
        changes = compare_entries(
            {("Kept",): {"Stats": {"HP": 5}, "Nullable": None}, ("Removed",): "old"},
            {("Kept",): {"Stats": {"HP": 6}}, ("Added",): "new"},
        )
        self.assertEqual([x["status"] for x in changes], ["added", "modified", "removed"])
        fields = changes[1]["fields"]
        self.assertEqual(fields[0], {"path": ["Nullable"], "before_present": True,
                                     "after_present": False, "before": None})
        self.assertEqual(fields[1]["path"], ["Stats", "HP"])
        self.assertEqual((fields[1]["before"], fields[1]["after"]), (5, 6))

    def test_named_lists_match_by_identity_and_keep_form_variants(self):
        normal = {"Species": "Meowth", "Type": "Normal"}
        form = {"Species": "Meowth", "Form": "Galar", "Type": "Steel"}
        self.assertEqual(len(entries([normal, form], "pokedex")), 2)
        self.assertEqual(field_changes([normal, form], [form, normal]), [])
        changed = {**form, "Type": "Dark"}
        self.assertEqual(field_changes([normal, form], [changed, normal])[0]["path"],
                         ["Meowth (Galar)", "Type"])

    def test_duplicate_lists_are_preserved_and_duplicate_entries_fail(self):
        before = [{"Name": "Repeated", "Value": 1}, {"Name": "Repeated", "Value": 2}]
        after = [{"Name": "Repeated", "Value": 3}, {"Name": "Repeated", "Value": 2}]
        self.assertEqual(field_changes(before, after)[0]["before"], before)
        with self.assertRaises(ValueError):
            entries(before, "entries")

    def test_pokemon_moves_match_by_name_for_precise_differences(self):
        before = [{"Move": "Tackle", "Level": 1}, {"Move": "Growl", "Level": 3}]
        after = [{"Move": "Growl", "Level": 2}, {"Move": "Tackle", "Level": 1}]
        fields = field_changes(before, after)
        self.assertEqual(len(fields), 1)
        self.assertEqual(fields[0]["path"], ["Growl", "Level"])
        self.assertEqual((fields[0]["before"], fields[0]["after"]), (3, 2))

    def test_scalar_arrays_empty_values_and_json_types_are_not_lost(self):
        for before, after in ((["A", "B"], ["B", "A"]), (None, ""), (False, 0), ({}, [])):
            self.assertTrue(field_changes(before, after))
        self.assertEqual(field_changes(MISSING, None)[0]["after"], None)
        self.assertFalse(field_changes(MISSING, None)[0]["before_present"])
        self.assertTrue(field_changes({"Flag": False}, {"Flag": 0}))

    def test_features_items_and_statuses_retain_hierarchy_and_metadata(self):
        feature_data = {"Ace": {"category": "Core", "branches": [
            {"Name": "Default", "Source": "Core", "features": [{"Name": "Train", "Effect": "A"}]}]}}
        flat = entries(feature_data, "features")
        self.assertEqual(flat[("Ace", "Class details")], {"category": "Core"})
        self.assertEqual(flat[("Ace", "Default", "Branch details")]["Source"], "Core")
        self.assertEqual(flat[("Ace", "Default", "Train")]["Effect"], "A")
        items = entries({"Medicine": {"Healing": [{"Name": "Potion", "Price": 200}], "Note": "Rules"}}, "items")
        self.assertEqual(items[("Medicine", "Healing", "Potion")]["Price"], 200)
        self.assertEqual(items[("Medicine", "Note")], "Rules")
        self.assertEqual(entries({"Persistent": {"Burned": "Effect"}}, "statuses"),
                         {("Persistent", "Burned"): "Effect"})

    def test_missing_source_and_invalid_json_fail_generation(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            (site / "ptucore").mkdir()
            (site / "ptucore" / "moves.html").write_text("no source", encoding="utf-8")
            with self.assertRaises(ValueError):
                source_paths(site, "core", "moves", "entries")
            (site / "ptucore" / "features.html").write_text(
                '"/ptu/data/features/features_core.min.json"', encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                build_report(site)
            (site / "data" / "features").mkdir(parents=True)
            (site / "data" / "features" / "features_core.json").write_text("{", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                build_report(site)


class RepositoryIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report(SITE)

    def test_all_sections_and_shared_sources_match_the_actual_pages(self):
        for dataset, comparison in self.report["comparisons"].items():
            sections = {section["id"]: section for section in comparison["sections"]}
            self.assertEqual(set(sections), {section[0] for section in SECTIONS})
            for section in sections.values():
                for paths in section["sources"].values():
                    self.assertTrue(all(".min." not in path and (SITE / path).is_file() for path in paths))
                for status, count in section["counts"].items():
                    self.assertEqual(count, sum(x["status"] == status for x in section["changes"]))
            self.assertEqual(sections["pokeedges"]["changes"], [])
            if dataset == "community":
                for section_id in ("features", "edges", "statuses"):
                    self.assertEqual(sections[section_id]["changes"], [])
            else:
                self.assertEqual(sections["items"]["sources"][dataset], ["data/items/items_community.json"])
                self.assertEqual(sections["ability-keywords"]["sources"][dataset], ["data/abilities/keywords_community.json"])
            self.assertEqual(len(sections["pokedex"]["sources"]["core"]), 4)
            self.assertEqual(len(sections["pokedex"]["sources"][dataset]), 5)
            self.assertTrue(any(x["name"] == "Sprigatito" and x["status"] == "added"
                                for x in sections["pokedex"]["changes"]))

    def test_report_is_deterministic(self):
        self.assertEqual(self.report, build_report(SITE))


if __name__ == "__main__":
    unittest.main()
