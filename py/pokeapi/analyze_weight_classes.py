#!/usr/bin/env python3
"""Compare les hypotheses de Weight Class sans modifier les Pokedex.

    python py/pokeapi/analyze_weight_classes.py

Exclut .min.json, poids inconnus et plages. Deduplique les fiches identiques
entre versions, mais conserve les divergences. Separe les fandex.
Reconstitue les poids avant correction avec weights_changes.csv uniquement
si la valeur actuelle correspond exactement a la colonne after.
Teste les seuils lbs 25/55/110/220/440 et kg 11/25/50/100/200, avec > ou >=,
sans arrondi, avec troncature, arrondi au plus proche (demi superieur ou pair),
ou plafond. Compare aussi les livres calculees depuis les kg et PokeAPI.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal, ROUND_CEILING, ROUND_DOWN, ROUND_HALF_EVEN, ROUND_HALF_UP
import json
from pathlib import Path
import re

from compare_height_weight import HERE, ROOT, load_mapping, load_reference, normalize, parse_measurements


POUND = Decimal(".45359237")
ROUNDS = {"raw": None, "truncate": ROUND_DOWN, "nearest_half_up": ROUND_HALF_UP,
          "nearest_even": ROUND_HALF_EVEN, "ceiling": ROUND_CEILING}
SOURCES = ("displayed_lb", "kg_to_lb", "pokeapi_lb", "displayed_kg", "pokeapi_kg")


def predicted_class(value: Decimal, source: str, rounding: str, operator: str) -> int:
    if ROUNDS[rounding] is not None:
        value = value.to_integral_value(rounding=ROUNDS[rounding])
    bounds = (25, 55, 110, 220, 440) if source.endswith("lb") else (11, 25, 50, 100, 200)
    return 1 + sum(value > bound if operator == ">" else value >= bound for bound in bounds)


def write_csv(path: Path, fields: list[str], rows: list[dict]):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def collect(root: Path, changes: Path, mapping: dict, reference: dict):
    previous = {}
    if changes.exists():
        with changes.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                previous[row["file"], row["species"], row["form"]] = row
    cases, exclusions, stale, reconstructed = {}, Counter(), [], 0
    for path in sorted(root.rglob("pokedex*.json")):
        if path.name.endswith(".min.json"):
            continue
        file = path.relative_to(root).as_posix()
        scope = "fandex" if "fandex" in path.relative_to(root).parts else "canonical"
        for entry in json.loads(path.read_text(encoding="utf-8-sig")):
            species, form = entry["Species"], entry.get("Form") or ""
            other = entry.get("Other Information", {})
            size = other.get("Size Information", other.get("Size", {}))
            current = size.get("Weight", "")
            old = current
            row = previous.get((file, species, form))
            if row:
                if current == row["after"]:
                    old = row["before"]
                    reconstructed += 1
                else:
                    stale.append(f"{file}: {species} {form}")
            slug = mapping.get(normalize(f"{species} {form}"))
            for snapshot, raw in (("current", current), ("original", old)):
                reason = None
                if not isinstance(raw, str) or not raw:
                    reason = "missing"
                elif "?" in raw:
                    reason = "unknown"
                if reason:
                    exclusions[f"{snapshot}/{scope}/{reason}"] += 1
                    continue
                label = re.search(r"\((?:Weight Class\s+)?(\d+)\)\s*$", raw, re.IGNORECASE)
                # Typographie presente pour Snivy : '17.9. lbs.' -> 17.9 lbs.
                parsed = re.sub(r"(\d+\.\d+)\.(?=\s*lbs?\b)", r"\1", raw)
                measures = parse_measurements(parsed, "Weight")
                if any(m.low != m.high for m in measures):
                    reason = "range"
                elif not label:
                    reason = "missing_class"
                elif not measures:
                    reason = "unparseable"
                if reason:
                    exclusions[f"{snapshot}/{scope}/{reason}"] += 1
                    continue
                kg = next((m.low for m in measures if m.unit == "kg"), None)
                lb = next((m.low / POUND for m in measures if m.unit == "lb"), None)
                api_kg = reference.get(slug, {}).get("weight")
                values = {"displayed_lb": lb, "displayed_kg": kg,
                          "kg_to_lb": kg / POUND if kg is not None else None,
                          "pokeapi_kg": api_kg, "pokeapi_lb": api_kg / POUND if api_kg is not None else None}
                wc = int(label[1])
                key = (snapshot, scope, species, form, kg, lb, wc)
                if key not in cases:
                    cases[key] = dict(snapshot=snapshot, scope=scope, species=species, form=form,
                                      raw=raw, actual_class=wc, values=values, locations=[])
                cases[key]["locations"].append(file)
    return list(cases.values()), dict(exclusions), stale, reconstructed


def analyze(cases: list[dict]):
    ranking, exceptions, disagreements, conflicts = [], [], [], []
    for snapshot in ("original", "current"):
        for scope in ("canonical", "fandex"):
            subset = [c for c in cases if c["snapshot"] == snapshot and c["scope"] == scope]
            if not subset:
                continue
            for source in SOURCES:
                usable = [c for c in subset if c["values"][source] is not None]
                if not usable:
                    continue
                for rounding in ROUNDS:
                    for operator in (">", ">="):
                        bad = sum(predicted_class(c["values"][source], source, rounding, operator) != c["actual_class"] for c in usable)
                        ranking.append(dict(snapshot=snapshot, scope=scope, source=source,
                                            rounding=rounding, operator=operator, compared=len(usable),
                                            excluded=len(subset) - len(usable), mismatches=bad,
                                            match_percent=round(100 * (len(usable) - bad) / len(usable), 4)))
            by_weight = defaultdict(list)
            for case in subset:
                values = case["values"]
                kg, lb = values["displayed_kg"], values["displayed_lb"]
                by_weight[kg, lb].append(case)
                if lb is None:
                    continue
                raw_class = predicted_class(lb, "displayed_lb", "raw", ">")
                rounded_class = predicted_class(lb, "displayed_lb", "nearest_half_up", ">")
                base = dict(snapshot=snapshot, scope=scope, species=case["species"], form=case["form"],
                            raw_weight=case["raw"], actual_class=case["actual_class"],
                            pounds_raw_class=raw_class, pounds_rounded_class=rounded_class,
                            locations="; ".join(case["locations"]))
                if raw_class != case["actual_class"]:
                    exceptions.append(base)
                if raw_class != rounded_class:
                    disagreements.append(base)
            for (kg, lb), group in by_weight.items():
                classes = sorted({c["actual_class"] for c in group})
                if len(classes) > 1:
                    conflicts.append(dict(snapshot=snapshot, scope=scope, kg=kg, lb=lb,
                                          classes=", ".join(map(str, classes)),
                                          pokemon="; ".join(f"{c['species']} {c['form']}: {c['actual_class']}".strip() for c in group)))
    ranking.sort(key=lambda r: (r["snapshot"], r["scope"], -r["compared"], r["mismatches"], r["source"], r["rounding"], r["operator"]))
    return ranking, exceptions, disagreements, conflicts


def generation_comparison(cases: list[dict]):
    rows = []
    models = [("displayed_lb", "raw", ">"), ("displayed_lb", "nearest_half_up", ">"),
              ("displayed_lb", "nearest_half_up", ">="), ("displayed_kg", "raw", ">=")]
    for snapshot in ("original", "current"):
        canonical = [c for c in cases if c["snapshot"] == snapshot]
        files = sorted({location for c in canonical for location in c["locations"]})
        for file in files:
            subset = [c for c in canonical if file in c["locations"]]
            for source, rounding, operator in models:
                usable = [c for c in subset if c["values"][source] is not None]
                rows.append(dict(snapshot=snapshot, file=file, source=source, rounding=rounding,
                                 operator=operator, compared=len(usable),
                                 mismatches=sum(predicted_class(c["values"][source], source, rounding, operator) != c["actual_class"] for c in usable)))
    return rows


def model_label(source, rounding, operator):
    unit = {"displayed_lb": "lbs", "displayed_kg": "kg", "kg_to_lb": "kg convertis en lbs"}[source]
    mode = {"raw": "sans arrondi", "nearest_half_up": "arrondi proche", "nearest_even": "arrondi pair",
            "truncate": "tronque", "ceiling": "plafond"}[rounding]
    return f"{unit}, {mode}, {operator}"


def file_analysis(cases: list[dict]):
    summaries, hypotheses, exceptions = [], [], []
    files = sorted({file for case in cases for file in case["locations"]})
    for file in files:
        original = [c for c in cases if c["snapshot"] == "original" and file in c["locations"]]
        current = [c for c in cases if c["snapshot"] == "current" and file in c["locations"]]
        models = []
        for source in ("displayed_lb", "displayed_kg", "kg_to_lb"):
            for rounding in ROUNDS:
                for operator in (">", ">="):
                    results = {}
                    for snapshot, subset in (("original", original), ("current", current)):
                        usable = [c for c in subset if c["values"][source] is not None]
                        if not usable:
                            continue
                        bad = sum(predicted_class(c["values"][source], source, rounding, operator) != c["actual_class"] for c in usable)
                        results[snapshot] = dict(compared=len(usable), excluded=len(subset) - len(usable), mismatches=bad)
                        hypotheses.append(dict(file=file, snapshot=snapshot, source=source, rounding=rounding,
                                               operator=operator, **results[snapshot]))
                    if "original" in results:
                        models.append(dict(source=source, rounding=rounding, operator=operator, **results))
        if not models:
            continue
        def rank(model):
            # Couverture prioritaire ; parmi les ex aequo, prefere une regle
            # simple sur une unite affichee plutot qu'une conversion derivee.
            return (model["original"]["excluded"], model["original"]["mismatches"],
                    ["raw", "nearest_half_up", "truncate", "ceiling", "nearest_even"].index(model["rounding"]),
                    ["displayed_lb", "displayed_kg", "kg_to_lb"].index(model["source"]),
                    model["operator"] != (">=" if model["source"] == "displayed_kg" else ">"))
        chosen = min(models, key=rank)
        tied = [model for model in models if rank(model)[:2] == rank(chosen)[:2]]
        source, rounding, operator = (chosen[k] for k in ("source", "rounding", "operator"))
        label = model_label(source, rounding, operator)
        row = dict(file=file, rule=label, source=source, rounding=rounding, operator=operator,
                   compared=chosen["original"]["compared"], excluded=chosen["original"]["excluded"],
                   original_errors=chosen["original"]["mismatches"], current_errors=chosen["current"]["mismatches"],
                   tied_hypotheses=len(tied), equally_fitting_rules="; ".join(model_label(m["source"], m["rounding"], m["operator"]) for m in tied))
        summaries.append(row)
        for snapshot, subset in (("original", original), ("current", current)):
            for case in subset:
                value = case["values"][source]
                if value is None:
                    continue
                expected = predicted_class(value, source, rounding, operator)
                if expected != case["actual_class"]:
                    exceptions.append(dict(file=file, snapshot=snapshot, rule=label,
                                           species=case["species"], form=case["form"], weight=case["raw"],
                                           actual_class=case["actual_class"], predicted_class=expected))
    return summaries, hypotheses, exceptions


def file_report(summaries: list[dict], exceptions: list[dict]) -> str:
    lines = ["# Weight Class : analyse fichier par fichier", "",
             "Aucun Pokedex modifie. Les .min.json, poids inconnus et plages sont exclus. Chaque chemin est traite separement, y compris les fandex.", "",
             "La regle est choisie sur les poids AVANT correction PokeAPI, puis testee sans changement sur les poids actuels. Parmi les hypotheses ex aequo, une regle simple est presentee : ce choix ne prouve pas la convention d'origine. Les autres hypotheses equivalentes sont dans file_summary.csv et file_hypotheses.csv.", "",
             "| Fichier | Regle representative | Fiches analysees | Ecarts avant | Ecarts actuels |", "|---|---|---:|---:|---:|"]
    for row in summaries:
        lines.append(f"| {row['file']} | {row['rule']} | {row['compared']} | {row['original_errors']} | {row['current_errors']} |")
    lines += ["", "## Exceptions actuelles selon la regle du fichier", ""]
    for row in summaries:
        errors = [e for e in exceptions if e["file"] == row["file"] and e["snapshot"] == "current"]
        if not errors:
            continue
        lines += [f"### {row['file']}", "", f"Regle representative : {row['rule']}.", "",
                  "| Pokemon / forme | Poids | Classe presente | Classe predite |", "|---|---|---:|---:|"]
        for error in errors:
            name = f"{error['species']} {error['form']}".strip()
            lines.append(f"| {name} | {error['weight']} | {error['actual_class']} | {error['predicted_class']} |")
        lines.append("")
    return "\n".join(lines) + "\n"


def report_markdown(ranking: list[dict], exceptions: list[dict]) -> str:
    lines = ["# Analyse des Weight Class", "", "Aucun Pokedex modifie. .min.json, inconnues et plages exclus ; fiches identiques dedupliquees entre versions. Les fandex sont analyses separement.",
             "", "Les poids d'origine sont reconstitues via weights_changes.csv afin de tester la logique anterieure aux corrections PokeAPI.",
             "", "| Hypothese | Ecarts avant correction | Ecarts apres correction |", "|---|---:|---:|"]
    models = [("Livres sans arrondi, >", "displayed_lb", "raw", ">"),
              ("Livres arrondies au plus proche, >", "displayed_lb", "nearest_half_up", ">"),
              ("Livres arrondies au plus proche, >=", "displayed_lb", "nearest_half_up", ">="),
              ("Kilogrammes sans arrondi, >=", "displayed_kg", "raw", ">="),
              ("Kilogrammes tronques, >", "displayed_kg", "truncate", ">")]
    for label, source, rounding, operator in models:
        counts = []
        for snapshot in ("original", "current"):
            match = next(r for r in ranking if r["snapshot"] == snapshot and r["scope"] == "canonical"
                         and r["source"] == source and r["rounding"] == rounding and r["operator"] == operator)
            counts.append(f"{match['mismatches']} / {match['compared']}")
        lines.append(f"| {label} | {' | '.join(counts)} |")
    lines += ["", "Les livres sans arrondi expliquent le mieux les donnees parmi ces hypotheses. Certaines variantes sont equivalentes ou indiscernables sur cet echantillon : ce resultat ne prouve pas l'algorithme d'origine.",
              "", "Voir by_pokedex.csv pour les differences entre sources : notamment, la regle kg >= explique mieux le fichier 8g que la regle lbs >.",
              "", "Des poids strictement identiques portent des classes differentes (voir conflicting_classes.csv). Aucune regle fondee uniquement sur le poids ne peut tout expliquer.",
              "", "## Exceptions d'origine a la regle en livres sans arrondi", "", "| Pokemon / forme | Poids d'origine | Classe presente | Classe predite |", "|---|---|---:|---:|"]
    for row in exceptions:
        if row["snapshot"] == "original" and row["scope"] == "canonical":
            lines.append(f"| {row['species']} {row['form']} | {row['raw_weight']} | {row['actual_class']} | {row['pounds_raw_class']} |")
    lines += ["", "Les poids corriges peuvent changer la classe attendue sans que la classe stockee ait ete modifiee. Les exceptions actuelles sont detaillees dans exceptions.csv.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pokedex-dir", type=Path, default=ROOT / "ptu/data/pokedex")
    parser.add_argument("--changes", type=Path, default=HERE / "height_weight_audit/weights_changes.csv")
    parser.add_argument("--mapping", type=Path, default=HERE / "mapping.csv")
    parser.add_argument("--source", type=Path, default=HERE / "height_weight_audit/pokemon.csv")
    parser.add_argument("--output-dir", type=Path, default=HERE / "weight_class_analysis")
    args = parser.parse_args()
    cases, exclusions, stale, reconstructed = collect(args.pokedex_dir.resolve(), args.changes,
                                                     load_mapping(args.mapping), load_reference(args.source.read_bytes()))
    ranking, exceptions, disagreements, conflicts = analyze(cases)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "hypotheses.csv", list(ranking[0]), ranking)
    fields = ["snapshot", "scope", "species", "form", "raw_weight", "actual_class", "pounds_raw_class", "pounds_rounded_class", "locations"]
    write_csv(args.output_dir / "exceptions.csv", fields, exceptions)
    write_csv(args.output_dir / "rounding_disagreements.csv", fields, disagreements)
    write_csv(args.output_dir / "conflicting_classes.csv", ["snapshot", "scope", "kg", "lb", "classes", "pokemon"], conflicts)
    generations = generation_comparison(cases)
    write_csv(args.output_dir / "by_pokedex.csv", ["snapshot", "file", "source", "rounding", "operator", "compared", "mismatches"], generations)
    files, file_hypotheses, file_exceptions = file_analysis(cases)
    write_csv(args.output_dir / "file_summary.csv", list(files[0]), files)
    write_csv(args.output_dir / "file_hypotheses.csv", ["file", "snapshot", "source", "rounding", "operator", "compared", "excluded", "mismatches"], file_hypotheses)
    write_csv(args.output_dir / "file_exceptions.csv", ["file", "snapshot", "rule", "species", "form", "weight", "actual_class", "predicted_class"], file_exceptions)
    (args.output_dir / "by_file.md").write_text(file_report(files, file_exceptions), encoding="utf-8")
    (args.output_dir / "report.md").write_text(report_markdown(ranking, exceptions), encoding="utf-8")
    summary = dict(unique_cases=dict(Counter(f"{c['snapshot']}/{c['scope']}" for c in cases)),
                   exclusions_by_file_occurrence=exclusions, restored_weight_occurrences=reconstructed,
                   canonical_exact_pound_thresholds=dict(Counter(c["snapshot"] for c in cases if c["scope"] == "canonical" and c["values"]["displayed_lb"] in (25, 55, 110, 220, 440))),
                   stale_correction_rows=stale, method="Read only; exact weights; duplicate records across files collapsed")
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for snapshot in ("original", "current"):
        print(f"\n{snapshot} / canonical :")
        candidates = [r for r in ranking if r["snapshot"] == snapshot and r["scope"] == "canonical"
                      and r["source"] in {"displayed_lb", "displayed_kg"}]
        for row in sorted(candidates, key=lambda r: (r["mismatches"], r["source"], r["rounding"], r["operator"]))[:8]:
            print(f"  {row['source']} {row['rounding']} {row['operator']}: {row['mismatches']}/{row['compared']} ecarts")
    print(f"\nRapports : {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
