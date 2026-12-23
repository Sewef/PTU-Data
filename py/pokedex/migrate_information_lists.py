"""Store Diet, Habitat and Egg Groups as arrays in non-minified Pokédex files."""

import json
import re
from pathlib import Path


LIST_FIELDS = ("Diet", "Habitat", "Egg Groups")


def as_information_list(value):
    if isinstance(value, list):
        return value
    return [part.strip() for part in re.split(r"[,/]", value or "") if part.strip()]


def migrate_information(info):
    return {
        key: as_information_list(value) if key in LIST_FIELDS else value
        for key, value in info.items()
    }


def main():
    root = Path(__file__).resolve().parents[2] / "ptu/data/pokedex"
    count = 0
    for path in sorted(root.rglob("*.json")):
        if path.name.endswith(".min.json"):
            continue
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        for species in data:
            if "Other Information" in species:
                species["Other Information"] = migrate_information(species["Other Information"])
        updated = json.dumps(data, ensure_ascii=False, indent=2)
        if original.endswith("\n"):
            updated += "\n"
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            count += 1
    print(f"Migrated {count} files")


if __name__ == "__main__":
    main()
