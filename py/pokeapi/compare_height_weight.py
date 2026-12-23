#!/usr/bin/env python3
"""Audit en lecture seule des tailles/poids de tous les pokedex*.json.

Usage (depuis n'importe quel dossier) :
    python py/pokeapi/compare_height_weight.py
    python py/pokeapi/compare_height_weight.py --source pokemon.csv

La source est le CSV complet du depot officiel PokeAPI (formes incluses).
height est en decimetres, weight en hectogrammes : division par 10 pour
comparer les metres et kilogrammes avec Decimal. Les autres unites sont
converties (cm, mm, pieds/pouces, livres...). Les arrondis sont acceptes a
la precision affichee, ainsi que les plages contenant la valeur PokeAPI.
Une conversion entre deux representations arrondies coherentes est aussi
acceptee. Les classes PTU ne sont pas des mesures.

Les .min.json sont toujours exclus. differences.csv contient uniquement
les Pokemon avec un ecart, regroupes entre fichiers si leurs donnees sont
identiques. Les entrees sans correspondance/mesure sont comptees a part.
Code retour : 0 = audit termine (meme avec ecarts), 1 = erreur technique.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
from dataclasses import dataclass
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE_URL = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/pokemon.csv"
FIELDS = [
    "species", "form", "pokeapi_name", "different_fields", "height_local",
    "height_pokeapi_m", "weight_local", "weight_pokeapi_kg", "locations",
]


def normalize(value: str) -> str:
    return " ".join(value.split()).casefold()


def load_mapping(path: Path) -> dict[str, str]:
    mapping = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not {"species", "othername"} <= set(reader.fieldnames or []):
            raise ValueError(f"{path}: colonnes species,othername requises")
        for row in reader:
            key, slug = normalize(row["species"]), row["othername"].strip()
            if not key:
                continue
            if key in mapping and mapping[key] != slug:
                raise ValueError(f"{path}: correspondances contradictoires pour {key}")
            mapping[key] = slug
    return mapping


def load_reference(raw: bytes) -> dict[str, dict[str, Decimal]]:
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    if not {"identifier", "height", "weight"} <= set(reader.fieldnames or []):
        raise ValueError("Source PokeAPI invalide : identifier,height,weight requis")
    reference = {}
    for row in reader:
        slug = row["identifier"]
        if slug in reference:
            raise ValueError(f"Identifiant PokeAPI duplique : {slug}")
        reference[slug] = {}
        for field in ("height", "weight"):
            value = Decimal(row[field]) / 10
            if not value.is_finite() or value < 0:
                raise ValueError(f"Valeur PokeAPI invalide : {slug}/{field}")
            reference[slug][field] = value
    if not reference:
        raise ValueError("Source PokeAPI vide")
    return reference


NUMBER = r"(?<![\w.,+\-])([0-9]+(?:[.,][0-9]+)?)"
FACTORS = {
    "Height": {"m": "1", "cm": ".01", "mm": ".001", "dm": ".1",
               "ft": ".3048", "in": ".0254"},
    "Weight": {"kg": "1", "g": ".001", "t": "1000",
               "lb": ".45359237", "oz": ".028349523125"},
}


def decimal(value: str) -> Decimal:
    return Decimal(value.replace(",", "."))


def half_step(value: str) -> Decimal:
    return Decimal(1).scaleb(decimal(value).as_tuple().exponent) / 2


@dataclass(frozen=True)
class Measurement:
    unit: str
    low: Decimal
    high: Decimal
    low_tolerance: Decimal
    high_tolerance: Decimal

    def contains(self, expected: Decimal) -> bool:
        return self.low - self.low_tolerance <= expected <= self.high + self.high_tolerance


def parse_measurements(value: object, field: str) -> list[Measurement]:
    """Normalise les unites sans interpreter les nombres des classes PTU."""
    if not isinstance(value, str):
        return []
    text = value.lower().replace("\u2032", "'").replace("\u2033", '"')
    text = text.replace("\u2019", "'").replace("\u201d", '"')
    text = re.sub(r"\([^)]*\)", "", text)
    units = (r"mm|cm|dm|m|ft|feet|foot|inches|inch|in" if field == "Height"
             else r"k\s*g|kg|lbs?|pounds?|oz|g|t")
    found = []
    if field == "Height":
        # Un couple pieds/pouces est une seule mesure, precise au pouce.
        feet_pattern = NUMBER + r"\s*(?:'|ft\b|feet\b|foot\b)\s*([0-9]+(?:[.,][0-9]+)?)\s*(?:\"|in(?:ch(?:es)?)?\b)"
        def feet(match):
            inches = decimal(match[1]) * 12 + decimal(match[2])
            found.append(("in", inches * Decimal(".0254"), half_step(match[2]) * Decimal(".0254")))
            return " "
        text = re.sub(feet_pattern, feet, text)
        text = text.replace("'", " ft ").replace('"', " in ")
    for match in re.finditer(NUMBER + r"\s*(" + units + r")\b", text):
        unit = re.sub(r"\s+", "", match[2])
        unit = {"lbs": "lb", "pound": "lb", "pounds": "lb", "feet": "ft",
                "foot": "ft", "inch": "in", "inches": "in"}.get(unit, unit)
        factor = Decimal(FACTORS[field][unit])
        found.append((unit, decimal(match[1]) * factor, half_step(match[1]) * factor))
    grouped = {}
    for unit, metric, tolerance in found:
        grouped.setdefault(unit, []).append((metric, tolerance))
    result = []
    for unit, values in grouped.items():
        if len(values) > 1 and not re.search(r"\bto\b|\ba\b|\bà\b|[–—-]", value):
            continue  # Plusieurs valeurs sans plage explicite : ambigu.
        low, high = min(values), max(values)
        result.append(Measurement(unit, low[0], high[0], low[1], high[1]))
    return result


def compare(value: object, field: str, expected: Decimal) -> tuple[str, list[str]]:
    measurements = parse_measurements(value, field)
    if not measurements:
        return "uncomparable", []
    imperial_units = {"ft", "in", "lb", "oz"}
    matching = [m for m in measurements if m.contains(expected)]
    different = []
    for measurement in measurements:
        if measurement.contains(expected):
            continue
        # Ex. 0.51 m converti de 1'8" pour 0.5 m ; 407.8 lb pour 185 kg.
        # Une representation doit correspondre directement a PokeAPI, et
        # l'autre doit etre coherente avec elle a sa precision affichee.
        converted_rounding = any(
            (m.unit in imperial_units) != (measurement.unit in imperial_units)
            and m.low == m.high and measurement.low == measurement.high
            and (measurement.contains(m.low) or m.contains(measurement.low))
            for m in matching
        )
        if not converted_rounding:
            different.append(measurement.unit)
    return ("difference" if different else "match"), different


def audit_file(path: Path, mapping: dict, reference: dict, differences: dict, root: Path) -> tuple[dict, set]:
    doc = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(doc, list):
        raise ValueError(f"{path}: liste de Pokemon attendue")
    counts = Counter(entries=len(doc))
    used = set()
    for index, entry in enumerate(doc):
        if not isinstance(entry, dict) or not isinstance(entry.get("Species"), str):
            raise ValueError(f"{path}, index {index}: Species absent ou invalide")
        species = entry["Species"].strip()
        form = entry.get("Form") or ""
        if not isinstance(form, str):
            raise ValueError(f"{path}, index {index}: Form invalide")
        key = " ".join(part for part in (species, form.strip()) if part)
        normalized_key = normalize(key)
        used.add(normalized_key)
        slug = mapping.get(normalized_key, "")
        if not slug or slug not in reference:
            status = "missing_mapping" if not slug else "missing_pokeapi"
            counts[status] += 1
            continue
        counts["mapped_entries"] += 1
        other = entry.get("Other Information") or {}
        size = other.get("Size Information", other.get("Size", {})) if isinstance(other, dict) else {}
        if not isinstance(size, dict):
            size = {}
        different_fields = []
        for field in ("Height", "Weight"):
            raw_value = size.get(field)
            expected = reference[slug][field.lower()]
            status, units = compare(raw_value, field, expected)
            counts[status] += 1
            counts[f"{field.lower()}_{status}"] += 1
            if status == "difference":
                different_fields.append(f"{field} [{', '.join(units)}]")
        if different_fields:
            counts["different_entries"] += 1
            group_key = (species, form, slug, size.get("Height"), size.get("Weight"))
            if group_key not in differences:
                differences[group_key] = dict(
                    species=species, form=form, pokeapi_name=slug,
                    different_fields="; ".join(different_fields),
                    height_local=size.get("Height"), height_pokeapi_m=reference[slug]["height"],
                    weight_local=size.get("Weight"), weight_pokeapi_kg=reference[slug]["weight"],
                    locations=[],
                )
            differences[group_key]["locations"].append(f"{path.relative_to(root).as_posix()}#{index}")
    return dict(counts), used


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pokedex-dir", type=Path, default=ROOT / "ptu/data/pokedex")
    parser.add_argument("--mapping", type=Path, default=HERE / "mapping.csv")
    parser.add_argument("--source", type=Path, help="CSV officiel local pour travailler hors ligne")
    parser.add_argument("--output-dir", type=Path, default=HERE / "height_weight_audit")
    args = parser.parse_args()
    try:
        root = args.pokedex_dir.resolve()
        paths = sorted(p for p in root.rglob("pokedex*.json") if not p.name.endswith(".min.json"))
        if not paths:
            raise ValueError(f"Aucun pokedex*.json dans {args.pokedex_dir}")
        mapping = load_mapping(args.mapping)
        if args.source:
            raw = args.source.read_bytes()
        else:
            print("Telechargement du CSV complet officiel PokeAPI...", flush=True)
            with urlopen(SOURCE_URL, timeout=60) as response:
                raw = response.read()
        reference = load_reference(raw)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        # Conserve la source exacte pour pouvoir reproduire l'audit hors ligne.
        snapshot = args.output_dir / "pokemon.csv"
        if not args.source or args.source.resolve() != snapshot.resolve():
            snapshot.write_bytes(raw)
        total, by_file, used, differences = Counter(), {}, set(), {}
        for path in paths:
            counts, keys = audit_file(path, mapping, reference, differences, root)
            total.update(counts)
            used.update(keys)
            by_file[path.relative_to(root).as_posix()] = counts
        with (args.output_dir / "differences.csv").open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            for row in sorted(differences.values(), key=lambda row: (row["species"], row["form"], str(row["height_local"]), str(row["weight_local"]))):
                writer.writerow({**row, "locations": "; ".join(row["locations"])})
        summary = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "source": str(args.source.resolve()) if args.source else SOURCE_URL,
            "source_sha256": hashlib.sha256(raw).hexdigest(),
            "mapping_sha256": hashlib.sha256(args.mapping.read_bytes()).hexdigest(),
            "reference_pokemon_count": len(reference),
            "file_count": len(paths), "includes_minified": False,
            "comparison": "All recognized units converted; rounding to displayed precision; ranges accepted",
            "different_pokemon_count": len({(row["species"], row["form"]) for row in differences.values()}),
            "different_data_count": len(differences),
            "totals": dict(total), "files": by_file,
            "unmapped_keys": sorted(key for key in used if not mapping.get(key)),
            "unused_mapping_keys": sorted(set(mapping) - used),
            "mapping_slugs_absent_from_pokeapi": sorted(set(mapping.values()) - set(reference) - {""}),
        }
        (args.output_dir / "summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        print(f"{len(paths)} fichiers, {total['entries']} entrees, {len(reference)} references PokeAPI")
        print(f"{summary['different_pokemon_count']} Pokemon/formes avec un ecart ({len(differences)} lignes dans differences.csv)")
        for status in ("match", "difference", "missing_mapping", "missing_pokeapi", "uncomparable"):
            print(f"  {status}: {total[status]}")
        print(f"Rapports : {args.output_dir.resolve()}")
        return 0
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
