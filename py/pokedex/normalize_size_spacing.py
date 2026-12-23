"""Normalize Height/Weight spacing without changing measurements or labels."""

import json
import re
from pathlib import Path


def normalize_spacing(value):
    value = re.sub(r"\s+", " ", value).strip()
    value = re.sub(r"\s*/\s*", " / ", value)
    value = re.sub(r"(?<=\d)\s*'\s*(?=\d)", "' ", value)
    value = re.sub(r'(?<=\d)\s*"', '"', value)
    value = re.sub(r"(?<=\d)\s*k\s+g\b", " kg", value, flags=re.I)
    value = re.sub(r"(?<=\d)\s*(mm|cm|dm|kg|lbs?|oz|m|g|t)\b", r" \1", value, flags=re.I)
    value = re.sub(r"\s*\(\s*", " (", value)
    value = re.sub(r"\s*\)", ")", value)
    return value.strip()


def normalize_sizes(value):
    changed = 0
    if isinstance(value, dict):
        for key, item in value.items():
            if key in ("Height", "Weight") and isinstance(item, str):
                normalized = normalize_spacing(item)
                if normalized != item:
                    value[key] = normalized
                    changed += 1
            else:
                changed += normalize_sizes(item)
    elif isinstance(value, list):
        for item in value:
            changed += normalize_sizes(item)
    return changed


def main():
    root = Path(__file__).resolve().parents[2] / "ptu/data/pokedex"
    files = fields = 0
    for path in sorted(root.rglob("*.json")):
        if path.name.endswith(".min.json"):
            continue
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        changed = normalize_sizes(data)
        if changed:
            updated = json.dumps(data, ensure_ascii=False, indent=2)
            if original.endswith("\n"):
                updated += "\n"
            path.write_text(updated, encoding="utf-8", newline="\n")
            files += 1
            fields += changed
    print(f"Normalized {fields} fields in {files} files")


if __name__ == "__main__":
    main()
