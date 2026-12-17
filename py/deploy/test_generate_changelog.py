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
        self.assertEqual([x["status"] for x in changes], ["modified", "added", "removed"])
        fields = changes[0]["fields"]
        self.assertEqual(fields[1], {"path": ["Nullable"], "before_present": True,
                                     "after_present": False, "before": None})
        self.assertEqual(fields[0]["path"], ["Stats", "HP"])
        self.assertEqual((fields[0]["before"], fields[0]["after"]), (5, 6))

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

    def test_entries_and_fields_follow_selected_data_order_then_removed_core_order(self):
        core = {("Removed Z",): 1, ("Alpha",): 1, ("Removed A",): 1, ("Zulu",): 1}
        target = {("Zulu",): 2, ("Middle",): 2, ("Alpha",): 2}
        self.assertEqual([change["name"] for change in compare_entries(core, target)],
                         ["Zulu", "Middle", "Alpha", "Removed Z", "Removed A"])
        before = {"Effect": "old", "AC": "old", "Gone Z": "old", "Gone A": "old"}
        after = {"AC": "new", "Range": "new", "Effect": "new"}
        self.assertEqual([field["path"] for field in field_changes(before, after)],
                         [["AC"], ["Range"], ["Effect"], ["Gone Z"], ["Gone A"]])

    def test_branches_features_and_moves_follow_selected_list_order(self):
        before = {"branches": [{"Name": "First", "features": []},
                               {"Name": "Zulu", "features": [{"Name": "Alpha", "Effect": "old"},
                                                               {"Name": "Zulu", "Effect": "old"}]}]}
        after = {"branches": [{"Name": "Zulu", "features": [{"Name": "Zulu", "Effect": "new"},
                                                              {"Name": "New", "Effect": "added"},
                                                              {"Name": "Alpha", "Effect": "new"}]},
                              {"Name": "First", "features": [{"Name": "Added"}]}]}
        self.assertEqual([field["path"] for field in field_changes(before, after)], [
            ["branches", "Zulu", "features", "Zulu", "Effect"],
            ["branches", "Zulu", "features", "New"],
            ["branches", "Zulu", "features", "Alpha", "Effect"],
            ["branches", "First", "features", "Added"],
        ])
        self.assertEqual([field["path"] for field in field_changes(
            [{"Move": "Alpha", "Level": 1}, {"Move": "Zulu", "Level": 2}],
            [{"Move": "Zulu", "Level": 3}, {"Move": "Alpha", "Level": 4}])],
            [["Zulu", "Level"], ["Alpha", "Level"]])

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
        self.assertEqual(flat, {("Ace",): feature_data["Ace"]})
        items = entries({"Medicine": {"Healing": [{"Name": "Potion", "Price": 200}], "Note": "Rules"}}, "items")
        self.assertEqual(items[("Medicine", "Healing", "Potion")]["Price"], 200)
        self.assertEqual(items[("Medicine", "Note")], "Rules")
        self.assertEqual(entries({"Persistent": {"Burned": "Effect"}}, "statuses"),
                         {("Persistent", "Burned"): "Effect"})

    def test_feature_changes_are_grouped_by_class_without_losing_details(self):
        core = {"Ace": {"category": "Core", "branches": [
            {"Name": "Default", "Source": "Core", "features": [
                {"Name": "Train", "Effect": "Old", "Cost": 1},
                {"Name": "Removed", "Effect": "Gone"}]}]}}
        target = {"Ace": {"category": "Homebrew", "branches": [
            {"Name": "Default", "Source": "Homebrew", "features": [
                {"Name": "New", "Effect": "Added"},
                {"Name": "Train", "Effect": "New", "Cost": 2}]},
            {"Name": "Advanced", "features": [{"Name": "Train", "Effect": "Different branch"}]}]}}
        changes = compare_entries(entries(core, "features"), entries(target, "features"))
        self.assertEqual(len(changes), 1)
        self.assertEqual((changes[0]["name"], changes[0]["status"]), ("Ace", "modified"))
        fields = {tuple(field["path"]): field for field in changes[0]["fields"]}
        self.assertEqual(set(fields), {
            ("category",), ("branches", "Default", "Source"), ("branches", "Advanced"),
            ("branches", "Default", "features", "New"),
            ("branches", "Default", "features", "Removed"),
            ("branches", "Default", "features", "Train", "Effect"),
            ("branches", "Default", "features", "Train", "Cost"),
        })
        self.assertFalse(fields[("branches", "Default", "features", "New")]["before_present"])
        self.assertFalse(fields[("branches", "Default", "features", "Removed")]["after_present"])
        self.assertEqual(fields[("branches", "Default", "features", "Train", "Effect")]["before"], "Old")

    def test_whole_classes_are_added_removed_and_reordering_is_ignored(self):
        first = {"Name": "First", "Effect": "A"}
        second = {"Name": "Second", "Effect": "B"}
        cls = {"branches": [{"Name": "Default", "features": [first, second]},
                            {"Name": "Other", "features": [first]}]}
        reordered = {"branches": [{"Name": "Other", "features": [first]},
                                  {"Name": "Default", "features": [second, first]}]}
        self.assertEqual(compare_entries(entries({"Ace": cls}, "features"),
                                         entries({"Ace": reordered}, "features")), [])
        changes = compare_entries(entries({"Removed": cls}, "features"),
                                  entries({"Added": cls}, "features"))
        self.assertEqual([(change["name"], change["status"]) for change in changes],
                         [("Added", "added"), ("Removed", "removed")])
        self.assertEqual(changes[0]["fields"][0]["after"], cls)
        self.assertEqual(changes[1]["fields"][0]["before"], cls)

    def test_ambiguous_feature_or_branch_names_fail(self):
        feature = {"Name": "Repeated", "Effect": "A"}
        with self.assertRaises(ValueError):
            entries({"Ace": {"branches": [{"Name": "Default", "features": [feature, feature]}]}}, "features")
        branch = {"Name": "Default", "features": [feature]}
        with self.assertRaises(ValueError):
            entries({"Ace": {"branches": [branch, branch]}}, "features")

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
                feature_changes = sections["features"]["changes"]
                feature_sources = set()
                for source in sections["features"]["sources"].values():
                    for path in source:
                        feature_sources.update(json.loads((SITE / path).read_text(encoding="utf-8")))
                self.assertEqual(len({change["name"] for change in feature_changes}), len(feature_changes))
                self.assertTrue(all(change["name"] in feature_sources for change in feature_changes))
                self.assertEqual(sections["items"]["sources"][dataset], ["data/items/items_community.json"])
                self.assertEqual(sections["ability-keywords"]["sources"][dataset], ["data/abilities/keywords_community.json"])
            self.assertEqual(len(sections["pokedex"]["sources"]["core"]), 4)
            self.assertEqual(len(sections["pokedex"]["sources"][dataset]), 5)
            self.assertEqual([Path(path).name for path in sections["pokedex"]["sources"][dataset]],
                             ["pokedex_core.json", "pokedex_7g.json", "pokedex_8g.json",
                              "pokedex_8g_hisui.json", "pokedex_9g.json"])
            self.assertTrue(any(x["name"] == "Sprigatito" and x["status"] == "added"
                                for x in sections["pokedex"]["changes"]))

    def test_report_is_deterministic(self):
        self.assertEqual(self.report, build_report(SITE))


if __name__ == "__main__":
    unittest.main()
