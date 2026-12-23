#!/usr/bin/env python3
"""Applique les regles par fichier aux Weight Class uniquement.

    python py/pokeapi/fix_weight_classes.py
    python py/pokeapi/fix_weight_classes.py --apply

Utilise les regles explicites de weight_class_analysis/file_summary.csv.
Exclut toujours pokedex_9g.json, .min.json, poids inconnus et plages.
Conserve exactement les poids, autres champs, formatage et fins de ligne.
Le CSV des modifications est ecrit avant l'application du plan valide.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re

from analyze_weight_classes import POUND, ROUNDS, predicted_class
from compare_height_weight import HERE, ROOT, parse_measurements
from fix_weights import WEIGHT_TOKEN


CLASS = re.compile(r"\((?:Weight Class\s+)?(?P<number>\d+)\)\s*$", re.IGNORECASE)


def corrected_class(value: str, source: str, rounding: str, operator: str):
    if "?" in value:
        return value, "unknown_preserved"
    label = CLASS.search(value)
    if not label:
        return value, "missing_class"
    parsed = re.sub(r"(\d+\.\d+)\.(?=\s*lbs?\b)", r"\1", value)
    measures = parse_measurements(parsed, "Weight")
    if any(m.low != m.high for m in measures):
        return value, "range_preserved"
    kg = next((m.low for m in measures if m.unit == "kg"), None)
    lb = next((m.low / POUND for m in measures if m.unit == "lb"), None)
    values = {"displayed_lb": lb, "displayed_kg": kg,
              "kg_to_lb": kg / POUND if kg is not None else None}
    weight = values[source]
    if weight is None:
        return value, "missing_unit"
    expected = predicted_class(weight, source, rounding, operator)
    if int(label["number"]) == expected:
        return value, "unchanged"
    return value[:label.start("number")] + str(expected) + value[label.end("number"):], "class"


def plan_file(path: Path, root: Path, rule: dict):
    before = path.read_bytes()
    text = before.decode("utf-8-sig")
    doc = json.loads(text)
    entries = []
    for entry in doc:
        other = entry.get("Other Information", {})
        size = other.get("Size Information", other.get("Size", {}))
        if "Weight" in size:
            entries.append((entry, size))
    tokens = list(WEIGHT_TOKEN.finditer(text))
    if len(tokens) != len(entries):
        raise ValueError(f"{path}: structure Weight inattendue")
    counts, changes, replacements = Counter(), [], []
    for token, (entry, size) in zip(tokens, entries):
        old = size["Weight"]
        if not isinstance(old, str) or json.loads(token[1]) != old:
            raise ValueError(f"{path}: association Weight ambigue")
        new, reason = corrected_class(old, rule["source"], rule["rounding"], rule["operator"])
        counts[reason] += 1
        if new == old:
            continue
        changes.append(dict(file=path.relative_to(root).as_posix(), species=entry["Species"],
                            form=entry.get("Form") or "", rule=rule["rule"], before=old, after=new))
        replacements.append((token.start(1), token.end(1), json.dumps(new, ensure_ascii=False)))
        size["Weight"] = new
    for start, end, value in reversed(replacements):
        text = text[:start] + value + text[end:]
    if json.loads(text) != doc:
        raise ValueError(f"{path}: validation des remplacements echouee")
    after = (b"\xef\xbb\xbf" if before.startswith(b"\xef\xbb\xbf") else b"") + text.encode("utf-8")
    return before, after, changes, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pokedex-dir", type=Path, default=ROOT / "ptu/data/pokedex")
    parser.add_argument("--rules", type=Path, default=HERE / "weight_class_analysis/file_summary.csv")
    parser.add_argument("--report", type=Path, default=HERE / "weight_class_analysis/class_changes.csv")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    with args.rules.open(encoding="utf-8-sig", newline="") as handle:
        rules = {row["file"]: row for row in csv.DictReader(handle)}
    for file, rule in rules.items():
        if rule["source"] not in {"displayed_lb", "displayed_kg", "kg_to_lb"} or rule["rounding"] not in ROUNDS or rule["operator"] not in {">", ">="}:
            raise ValueError(f"Regle invalide : {file}")
    root = args.pokedex_dir.resolve()
    plans, changes, counts = [], [], Counter()
    for path in sorted(root.rglob("pokedex*.json")):
        if path.name.endswith(".min.json") or path.name == "pokedex_9g.json":
            continue
        rule = rules.get(path.relative_to(root).as_posix())
        if rule is None:
            raise ValueError(f"Regle manquante : {path}")
        before, after, rows, stats = plan_file(path, root, rule)
        counts.update(stats)
        if rows:
            plans.append((path, before, after))
            changes.extend(rows)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    with args.report.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["file", "species", "form", "rule", "before", "after"])
        writer.writeheader()
        writer.writerows(changes)
    if args.apply:
        if any(path.read_bytes() != before for path, before, _ in plans):
            raise ValueError("Un Pokedex a change pendant la preparation ; relancer le script")
        for path, _, after in plans:
            path.write_bytes(after)
    print(f"{len(changes)} corrections {'appliquees' if args.apply else 'prevues'}, {len(plans)} fichiers")
    print(dict(counts))
    print(f"Rapport : {args.report.resolve()}")


if __name__ == "__main__":
    main()
