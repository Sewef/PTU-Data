"""Migrate non-minified Pokédex ability slots to categorized arrays."""

import json
import re
from pathlib import Path


ABILITY_KEY = re.compile(r"^(Basic|Adv|Adb|Ad|High) Ability\s*(\d+)?(?: \(([^)]+)\))?$")


def migrate_information(info):
    groups = {"Basic": {}, "Advanced": {}, "High": {}}
    for key, value in info.items():
        match = ABILITY_KEY.fullmatch(key)
        if not match:
            continue
        tier, number, qualifier = match.groups()
        tier = {"Adv": "Advanced", "Adb": "Advanced", "Ad": "Advanced"}.get(tier, tier)
        values = value if isinstance(value, list) else [value]
        values = [f"{name} ({qualifier})" if qualifier else name for name in values if name]
        groups[tier].setdefault(int(number or 1), []).extend(values)
    if not any(groups.values()):
        return info
    abilities = {
        tier: [values[0] if len(values) == 1 else values for _, values in sorted(slots.items())]
        for tier, slots in groups.items()
    }
    result = {}
    for key, value in info.items():
        if ABILITY_KEY.fullmatch(key):
            if "Abilities" not in result:
                result["Abilities"] = abilities
        else:
            result[key] = value
    return result


def main():
    root = Path(__file__).resolve().parents[2] / "ptu/data/pokedex"
    count = 0
    for path in sorted(root.rglob("*.json")):
        if path.name.endswith(".min.json"):
            continue
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        for species in data:
            if "Basic Information" in species:
                species["Basic Information"] = migrate_information(species["Basic Information"])
        updated = json.dumps(data, ensure_ascii=False, indent=2)
        if original.endswith("\n"):
            updated += "\n"
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            count += 1
    print(f"Migrated {count} files")


if __name__ == "__main__":
    main()
