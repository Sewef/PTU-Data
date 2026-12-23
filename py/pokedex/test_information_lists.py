import sys
import unittest
from pathlib import Path

from migrate_information_lists import migrate_information
from reorganize_pokedex import make_other_info

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pokesheets"))
from pokesheets_export import transform_entry


class InformationListsTest(unittest.TestCase):
    def test_migration_splits_separators_and_keeps_other_fields(self):
        info = migrate_information({
            "Diet": "Herbivore , Phototroph", "Habitat": "Forest, Grassland, Rainforest",
            "Egg Groups": "Monster / Plant", "Genders": "Genderless",
        })
        self.assertEqual(info, {
            "Diet": ["Herbivore", "Phototroph"], "Habitat": ["Forest", "Grassland", "Rainforest"],
            "Egg Groups": ["Monster", "Plant"], "Genders": "Genderless",
        })
        self.assertEqual(migrate_information(info), info)

    def test_empty_singleton_and_missing_fields(self):
        self.assertEqual(migrate_information({"Diet": "", "Habitat": "Urban"}),
                         {"Diet": [], "Habitat": ["Urban"]})
        self.assertEqual(migrate_information({}), {})

    def test_reorganization_produces_arrays(self):
        info = make_other_info({
            "Diet": "Herbivore, Phototroph", "Habitat": ["Forest", "Grassland"],
            "Breeding Information": {"Egg Group": "Monster / Plant"},
        })
        self.assertEqual(info["Diet"], ["Herbivore", "Phototroph"])
        self.assertEqual(info["Habitat"], ["Forest", "Grassland"])
        self.assertEqual(info["Egg Groups"], ["Monster", "Plant"])

    def test_pokesheets_uses_arrays_directly(self):
        info = {"Diet": ["Herbivore", "Phototroph"], "Habitat": ["Forest"], "Egg Groups": ["Monster", "Plant"]}
        source = {"Species": "Test", "Moves": {"Level Up Move List": [{"Move": "Tackle", "Level": 1}]}}
        result = transform_entry({**source, "Other Information": info}, {}, "Core")
        self.assertEqual(result["diets"], info["Diet"])
        self.assertEqual(result["habitats"], info["Habitat"])
        self.assertEqual(result["eggGroups"], info["Egg Groups"])
        empty = transform_entry(source, {}, "Core")
        self.assertEqual((empty["diets"], empty["habitats"], empty["eggGroups"]), ([], [], []))


if __name__ == "__main__":
    unittest.main()
