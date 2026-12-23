#!/usr/bin/env python3
"""Corrige uniquement les poids PokeAPI, en preservant les Weight Class.

    python py/pokeapi/fix_weights.py --source py/pokeapi/height_weight_audit/pokemon.csv
    python py/pokeapi/fix_weights.py --source py/pokeapi/height_weight_audit/pokemon.csv --apply

Par defaut, produit seulement weights_changes.csv. --apply applique le plan.
Exclut toujours les .min.json et les entrees sans correspondance exacte
Species + Form dans mapping.csv. Preserve les plages couvrant plusieurs tailles.
Toute valeur contenant un point d'interrogation est laissee intacte.
La Weight Class et toute annotation finale sont conservees telles quelles.
Le poids affiche conserve sa precision PokeAPI, sans troncature.
Les livres sont converties exactement, puis arrondies
au dixieme. Le formatage des fichiers et tous les autres champs sont preserves.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen

from compare_height_weight import (
    HERE, ROOT, SOURCE_URL, compare, load_mapping, load_reference, normalize,
    parse_measurements,
)


WEIGHT_TOKEN = re.compile(r'"Weight"\s*:\s*("(?:[^"\\]|\\.)*")')
ANNOTATION = re.compile(r"\s*\([^()]*\)\s*$")


def format_weight(kg: Decimal) -> str:
    if not kg.is_finite() or kg < 0:
        raise ValueError(f"Poids invalide : {kg}")
    pounds = (kg / Decimal(".45359237")).quantize(Decimal(".1"), rounding=ROUND_HALF_UP)
    metric = format(kg, "f")
    if "." in metric:
        metric = metric.rstrip("0").rstrip(".")
    return f"{pounds} lbs / {metric} kg"


def corrected_weight(value: str, expected: Decimal) -> tuple[str, str]:
    if "?" in value:
        return value, "unknown_preserved"
    measurements = parse_measurements(value, "Weight")
    if any(m.low != m.high for m in measurements):
        return value, "range_preserved"
    metric = [m for m in measurements if m.unit in {"kg", "g", "t"}]
    status, _ = compare(value, "Weight", expected)
    wrong_weight = status != "match" or not metric or any(m.low != expected for m in metric)
    if wrong_weight:
        annotation = ANNOTATION.search(value)
        suffix = annotation[0] if annotation else ""
        return format_weight(expected) + suffix, "weight"
    return value, "unchanged"


def plan_file(path: Path, mapping: dict, reference: dict, root: Path):
    raw = path.read_bytes()
    text = raw.decode("utf-8-sig")
    doc = json.loads(text)
    if not isinstance(doc, list):
        raise ValueError(f"{path}: liste de Pokemon attendue")
    tokens = list(WEIGHT_TOKEN.finditer(text))
    weighted_entries = []
    for entry in doc:
        if not isinstance(entry, dict):
            raise ValueError(f"{path}: entree invalide")
        other = entry.get("Other Information", {})
        size = other.get("Size Information", other.get("Size", {})) if isinstance(other, dict) else {}
        if isinstance(size, dict) and "Weight" in size:
            weighted_entries.append((entry, size))
    if len(tokens) != len(weighted_entries):
        raise ValueError(f"{path}: structure Weight inattendue, aucune ecriture")
    changes, replacements, counts = [], [], Counter()
    for token, (entry, size) in zip(tokens, weighted_entries):
        old = size["Weight"]
        if not isinstance(old, str) or json.loads(token[1]) != old:
            raise ValueError(f"{path}: association Weight ambigue, aucune ecriture")
        species, form = entry["Species"], entry.get("Form") or ""
        slug = mapping.get(normalize(f"{species} {form}"))
        if not slug or slug not in reference:
            counts["unmapped"] += 1
            continue
        new, reason = corrected_weight(old, reference[slug]["weight"])
        counts[reason] += 1
        if new == old:
            continue
        changes.append(dict(file=path.relative_to(root).as_posix(), species=species,
                            form=form, pokeapi_name=slug, reason=reason, before=old, after=new))
        replacements.append((token.start(1), token.end(1), json.dumps(new, ensure_ascii=False)))
        size["Weight"] = new
    for start, end, value in reversed(replacements):
        text = text[:start] + value + text[end:]
    if json.loads(text) != doc:
        raise ValueError(f"{path}: validation des remplacements echouee")
    updated = (b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b"") + text.encode("utf-8")
    return raw, updated, changes, counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pokedex-dir", type=Path, default=ROOT / "ptu/data/pokedex")
    parser.add_argument("--mapping", type=Path, default=HERE / "mapping.csv")
    parser.add_argument("--source", type=Path, help="CSV officiel PokeAPI local")
    parser.add_argument("--output-dir", type=Path, default=HERE / "height_weight_audit")
    parser.add_argument("--apply", action="store_true", help="Appliquer les corrections dans les JSON sources")
    args = parser.parse_args()
    try:
        root = args.pokedex_dir.resolve()
        paths = sorted(p for p in root.rglob("pokedex*.json") if not p.name.endswith(".min.json"))
        if not paths:
            raise ValueError(f"Aucun pokedex*.json dans {root}")
        mapping = load_mapping(args.mapping)
        if args.source:
            raw = args.source.read_bytes()
        else:
            with urlopen(SOURCE_URL, timeout=60) as response:
                raw = response.read()
        reference = load_reference(raw)
        plans, changes, total = [], [], Counter()
        # Valide le plan complet avant toute modification d'un Pokedex.
        for path in paths:
            before, after, rows, counts = plan_file(path, mapping, reference, root)
            total.update(counts)
            if rows:
                plans.append((path, before, after))
                changes.extend(rows)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        report = args.output_dir / "weights_changes.csv"
        with report.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["file", "species", "form", "pokeapi_name", "reason", "before", "after"])
            writer.writeheader()
            writer.writerows(changes)
        if args.apply:
            # Refuse d'ecraser un fichier modifie depuis l'elaboration du plan.
            if any(path.read_bytes() != before for path, before, _ in plans):
                raise ValueError("Un Pokedex a change pendant la preparation ; relancer le script")
            for path, _, after in plans:
                path.write_bytes(after)
        mode = "appliquees" if args.apply else "prevues (simulation)"
        print(f"{len(changes)} corrections {mode}, {len(plans)} fichiers, "
              f"{len({(r['species'], r['form']) for r in changes})} Pokemon/formes")
        print(dict(total))
        print(f"Rapport : {report.resolve()}")
        return 0
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
