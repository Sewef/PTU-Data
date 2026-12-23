import sys
import unittest
from pathlib import Path

from migrate_abilities import migrate_information

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pokesheets"))
from pokesheets_export import map_abilities


class AbilitiesTest(unittest.TestCase):
    def test_migration_preserves_alternatives_and_qualifiers(self):
        info = migrate_information({
            "Type": ["Water"], "Basic Ability 1": ["Plus", "Minus"],
            "Adv Ability 1": "A", "Adv Ability 2 (Red)": "B",
            "Adv Ability 2 (Blue)": "C", "Adv Ability 3": "D",
            "High Ability 1": "E", "High Ability 2": "F",
        })
        self.assertEqual(info, {
            "Type": ["Water"], "Abilities": {
                "Basic": [["Plus", "Minus"]],
                "Advanced": ["A", ["B (Red)", "C (Blue)"], "D"],
                "High": ["E", "F"],
            },
        })
        self.assertEqual(migrate_information(info), info)

    def test_export_includes_all_categories_and_alternatives(self):
        info = {"Abilities": {
            "Basic": [["Plus", "Minus"]], "Advanced": ["A", "B", "C"], "High": ["D", "E"],
        }}
        names = ["Plus", "Minus", "A", "B", "C", "D", "E"]
        database = {name.lower(): {"name": name, "effect": f"Effect {name}"} for name in names}
        basics, advanced, highs, basic_names, advanced_names, high_names = map_abilities(info, database)
        self.assertEqual(basic_names, ["Plus", "Minus"])
        self.assertEqual(advanced_names, ["A", "B", "C"])
        self.assertEqual(high_names, ["D", "E"])
        self.assertEqual([x["effect"] for x in basics + advanced + highs], [f"Effect {name}" for name in names])

    def test_empty_categories(self):
        self.assertEqual(map_abilities({"Abilities": {"Basic": [], "Advanced": [], "High": []}}, {}),
                         ([], [], [], [], [], []))


if __name__ == "__main__":
    unittest.main()
