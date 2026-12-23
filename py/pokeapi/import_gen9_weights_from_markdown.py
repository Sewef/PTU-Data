#!/usr/bin/env python3
"""Extrait les champs Weight du document Gen 9 et les injecte dans les JSON 9g.

    python py/pokeapi/import_gen9_weights_from_markdown.py
    python py/pokeapi/import_gen9_weights_from_markdown.py --apply

Source de reference : livres, kilogrammes ET Weight Class du document,
sans recalcul PokeAPI. Seules les differences de valeur sont modifiees,
pas les variations de presentation equivalentes. .min.json et '?' preserves.
Toutes les correspondances Species + Form sont validees avant ecriture.
"""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re

from compare_height_weight import HERE, ROOT, normalize
from fix_weights import WEIGHT_TOKEN


ALIASES = {
    "7pawmi": "Pawmi",
    "0ursaluna (bloodmoon)": "Ursaluna (Bloodmoon)",
    "paldean tauros combat breed": "Tauros Combat Breed",
    "paldean tauros blaze breed": "Tauros Blaze Breed",
    "paldean tauros aqua breed": "Tauros Aqua Breed",
    "paldean wooper": "Wooper Paldea",
}
WEIGHT = re.compile(
    r"(?P<lb>\d+(?:[.,]\d+)?)\s*lbs?\.?\s*/\s*"
    r"(?P<kg>\d+(?:[.,]\d+)?)\s*kg\s*\(Weight Class\s+(?P<wc>\d+)\)",
    re.IGNORECASE,
)
HEADING = re.compile(r"(?:#{1,6}\s+)?\*\*(.+?)\*\*(?:\s*\{#[^}]+\})?\s*")


def clean(value: str) -> str:
    value = re.sub(r"\\([^\w\s])", r"\1", value)
    return " ".join(value.split())


def weight_values(value: str):
    match = WEIGHT.fullmatch(clean(value))
    if not match:
        raise ValueError(f"Poids non reconnu : {value!r}")
    return Decimal(match["lb"].replace(",", ".")), Decimal(match["kg"].replace(",", ".")), int(match["wc"])


def extract(text: str) -> dict:
    last_heading = current = None
    extracted = {}
    # splitlines couperait aussi les \v qui separent poids et classe dans
    # une meme cellule du document. Ne couper que les lignes Markdown.
    for number, line in enumerate(text.split("\n"), 1):
        heading = HEADING.fullmatch(line.strip())
        if heading:
            name = clean(heading[1])
            if name == "Base Stats":
                current = last_heading
            last_heading = name
        if not re.match(r"^\|\s*Size:", line):
            continue
        if not current:
            raise ValueError(f"Ligne {number}: Pokemon absent avant Size")
        cells = line.split("|")
        if len(cells) != 5:
            raise ValueError(f"Ligne {number}: trois cellules attendues pour Size")
        raw = clean(cells[3])
        match = WEIGHT.fullmatch(raw)
        if not match:
            raise ValueError(f"Ligne {number}: poids non reconnu : {raw!r}")
        weight = f"{match['lb'].replace(',', '.')} lbs / {match['kg'].replace(',', '.')} kg (Weight Class {int(match['wc'])})"
        canonical = ALIASES.get(normalize(current), current)
        key = normalize(canonical)
        if key in extracted:
            raise ValueError(f"Ligne {number}: Pokemon/forme duplique : {canonical}")
        extracted[key] = dict(name=canonical, source_heading=current, line=number, weight=weight, raw=raw)
    if not extracted:
        raise ValueError("Aucun poids extrait du document")
    return extracted


def plan_file(path: Path, root: Path, extracted: dict):
    before = path.read_bytes()
    text = before.decode("utf-8-sig")
    doc = json.loads(text)
    tokens = list(WEIGHT_TOKEN.finditer(text))
    if not isinstance(doc, list) or len(tokens) != len(doc):
        raise ValueError(f"{path}: un champ Weight attendu par fiche")
    changes, replacements, used = [], [], set()
    for entry, token in zip(doc, tokens):
        key = normalize(f"{entry['Species']} {entry.get('Form') or ''}")
        if key not in extracted:
            raise ValueError(f"{path}: aucune correspondance pour {key}")
        if key in used:
            raise ValueError(f"{path}: fiche dupliquee pour {key}")
        used.add(key)
        source = extracted[key]
        size = entry["Other Information"]["Size Information"]
        old, new = size["Weight"], source["weight"]
        if json.loads(token[1]) != old:
            raise ValueError(f"{path}: association Weight ambigue pour {key}")
        if "?" in old or "?" in new:
            continue
        if weight_values(old) == weight_values(new):
            continue
        changes.append(dict(file=path.relative_to(root).as_posix(), species=entry["Species"],
                            form=entry.get("Form") or "", source_heading=source["source_heading"],
                            source_line=source["line"], before=old, after=new))
        replacements.append((token.start(1), token.end(1), json.dumps(new)))
        size["Weight"] = new
    unused = set(extracted) - used
    if unused:
        raise ValueError(f"{path}: Pokemon du document absents du JSON : {sorted(unused)}")
    for start, end, value in reversed(replacements):
        text = text[:start] + value + text[end:]
    if json.loads(text) != doc:
        raise ValueError(f"{path}: validation des remplacements echouee")
    after = (b"\xef\xbb\xbf" if before.startswith(b"\xef\xbb\xbf") else b"") + text.encode("utf-8")
    return before, after, changes


def write_csv(path: Path, fields: list[str], rows):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=HERE / "height_weight_audit/Gen 9 Homebrew Raw Document.md")
    parser.add_argument("--pokedex-dir", type=Path, default=ROOT / "ptu/data/pokedex")
    parser.add_argument("--output-dir", type=Path, default=HERE / "gen9_document_weights")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    raw = args.source.read_bytes()
    extracted = extract(raw.decode("utf-8-sig"))
    root = args.pokedex_dir.resolve()
    paths = sorted(root.rglob("pokedex_9g.json"))
    if not paths:
        raise ValueError(f"Aucun pokedex_9g.json dans {root}")
    plans, changes = [], []
    for path in paths:
        before, after, rows = plan_file(path, root, extracted)
        if rows:
            plans.append((path, before, after))
            changes.extend(rows)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "extracted.csv", ["name", "source_heading", "line", "weight", "raw"], extracted.values())
    write_csv(args.output_dir / "changes.csv", ["file", "species", "form", "source_heading", "source_line", "before", "after"], changes)
    summary = dict(source=str(args.source.resolve()), source_sha256=hashlib.sha256(raw).hexdigest(),
                   extracted_count=len(extracted), matched_files=[p.relative_to(root).as_posix() for p in paths],
                   changes=len(changes), applied=args.apply)
    if args.apply:
        if any(path.read_bytes() != before for path, before, _ in plans):
            raise ValueError("Un Pokedex a change pendant la preparation ; relancer le script")
        for path, _, after in plans:
            path.write_bytes(after)
    (args.output_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(extracted)} poids extraits, correspondances completes dans {len(paths)} fichiers")
    print(f"{len(changes)} changements {'appliques' if args.apply else 'prevus'} pour {len({(r['species'], r['form']) for r in changes})} Pokemon/formes")
    print(f"Rapports : {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
