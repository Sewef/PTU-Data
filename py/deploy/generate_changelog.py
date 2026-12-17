"""Build the dataset comparison consumed by /ptu/changelog.html.

Run with: python py/deploy/generate_changelog.py [ptu_directory]
Only source JSON is read; minified files and Pokésheets exports are excluded.
"""

import argparse
import json
import re
from pathlib import Path


DATASETS = ("core", "community", "homebrew")
SECTIONS = (
    ("features", "Features", "features", "features"),
    ("edges", "Edges", "edges", "entries"),
    ("capabilities", "Capabilities", "capabilities", "entries"),
    ("pokeedges", "Poké Edges", "pokeedges", "entries"),
    ("abilities", "Abilities", "abilities", "entries"),
    ("ability-keywords", "Ability keywords", "abilities", "keywords"),
    ("moves", "Moves", "moves", "entries"),
    ("move-keywords", "Move keywords", "moves", "keywords"),
    ("pokedex", "Pokédex", "pokedex", "pokedex"),
    ("statuses", "Statuses", "statuses", "statuses"),
    ("items", "Items", "items", "items"),
)
MISSING = object()


def load_json(path):
    with path.open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def source_paths(site, dataset, page, kind):
    """Follow the same shared files as the dataset's actual section page."""
    if kind == "pokedex":
        # Match preset order: Core, Alola, Galar, Hisui, then Paldea.
        paths = sorted((site / "data" / "pokedex" / dataset).glob("*.json"),
                       key=lambda path: (path.name != "pokedex_core.json", path.name))
        paths = [path for path in paths if not path.name.endswith(".min.json")]
    else:
        html = (site / f"ptu{dataset}" / f"{page}.html").read_text(encoding="utf-8")
        sources = re.findall(r'/ptu/(data/[^"\s]+?\.json)', html)
        stem = "keywords" if kind == "keywords" else page
        paths = list(dict.fromkeys(site / source.replace(".min.json", ".json")
                                   for source in sources if Path(source).name.startswith(stem + "_")))
    if not paths:
        raise ValueError(f"No sources found for {dataset}/{page} ({kind})")
    return paths


def record_identity(record):
    if not isinstance(record, dict):
        return None
    if "Species" in record:
        return (str(record["Species"]), str(record.get("Form", "")))
    if "Name" in record:
        return (str(record["Name"]),)
    if "Move" in record:
        return (str(record["Move"]),)
    return None


def named_records(records):
    """Return an identity map only when matching cannot discard duplicates."""
    result = {}
    for record in records:
        identity = record_identity(record)
        if identity is None or identity in result:
            return None
        result[identity] = record
    return result


def identity_label(identity):
    return f"{identity[0]} ({identity[1]})" if len(identity) > 1 and identity[1] else identity[0]


def entries(data, kind):
    """Flatten section containers, keeping each record's complete contents."""
    result = {}

    def add(key, value):
        if key in result:
            raise ValueError(f"Duplicate entry: {key!r}")
        result[key] = value

    if kind == "features":
        for class_name, cls in data.items():
            branch_names = set()
            for branch in cls.get("branches", []):
                branch_name = branch["Name"]
                if branch_name in branch_names:
                    raise ValueError(f"Duplicate branch in {class_name!r}: {branch_name!r}")
                branch_names.add(branch_name)
                if named_records(branch.get("features", [])) is None:
                    raise ValueError(f"Unnamed or duplicate feature in {(class_name, branch_name)!r}")
            # One entry per class. Recursive comparison retains branch, feature,
            # and metadata changes beneath that class, matched by name.
            add((class_name,), cls)
    elif kind == "items":
        def walk(value, prefix):
            if isinstance(value, dict):
                for key, child in value.items():
                    walk(child, (*prefix, key))
            elif isinstance(value, list) and (mapped := named_records(value)) is not None:
                for identity, record in mapped.items():
                    add((*prefix, identity_label(identity)), record)
            else:
                add(prefix, value)
        walk(data, ())
    elif kind == "statuses":
        for category, statuses in data.items():
            if isinstance(statuses, dict):
                for name, value in statuses.items():
                    add((category, name), value)
            else:
                add((category,), statuses)
    elif isinstance(data, list):
        mapped = named_records(data)
        if mapped is None:
            raise ValueError("Unnamed or duplicate entry in source list")
        for identity, value in mapped.items():
            # Keep species and form as separate identity components.
            add(identity, value)
    elif isinstance(data, dict):
        for name, value in data.items():
            add((name,), value)
    else:
        raise ValueError(f"Unsupported section data: {type(data).__name__}")
    return result


def data_order(before, after):
    """Follow the selected dataset, then append removed keys in Core order."""
    return dict.fromkeys((*after, *before))


def field_changes(before, after, path=()):
    """Diff objects and named lists by identity, not their storage order."""
    if before is not MISSING and after is not MISSING:
        if isinstance(before, dict) and isinstance(after, dict):
            return [change for key in data_order(before, after)
                    for change in field_changes(before.get(key, MISSING), after.get(key, MISSING), (*path, key))]
        if isinstance(before, list) and isinstance(after, list):
            old, new = named_records(before), named_records(after)
            if old is not None and new is not None:
                return [change for key in data_order(old, new)
                        for change in field_changes(old.get(key, MISSING), new.get(key, MISSING),
                                                    (*path, identity_label(key)))]
        if type(before) is type(after) and before == after:
            return []
    change = {"path": list(path), "before_present": before is not MISSING,
              "after_present": after is not MISSING}
    if before is not MISSING:
        change["before"] = before
    if after is not MISSING:
        change["after"] = after
    return [change]


def compare_entries(core, target):
    changes = []
    for key in data_order(core, target):
        before, after = core.get(key, MISSING), target.get(key, MISSING)
        fields = field_changes(before, after)
        if not fields:
            continue
        status = "added" if before is MISSING else "removed" if after is MISSING else "modified"
        record = before if before is not MISSING else after
        name = identity_label(key) if isinstance(record, dict) and "Species" in record else " / ".join(key)
        changes.append({"name": name, "status": status, "fields": fields})
    return changes


def build_report(site):
    report = {"schema_version": 1, "base": "core", "comparisons": {}}
    loaded = {dataset: {} for dataset in DATASETS}
    sources = {dataset: {} for dataset in DATASETS}
    for section_id, label, page, kind in SECTIONS:
        for dataset in DATASETS:
            paths = source_paths(site, dataset, page, kind)
            combined = {}
            for path in paths:
                for key, value in entries(load_json(path), kind).items():
                    if key in combined:
                        raise ValueError(f"Duplicate entry across source files: {dataset}/{section_id}/{key!r}")
                    combined[key] = value
            loaded[dataset][section_id] = combined
            sources[dataset][section_id] = [path.relative_to(site).as_posix() for path in paths]
    for dataset in DATASETS[1:]:
        sections = []
        for section_id, label, page, _kind in SECTIONS:
            changes = compare_entries(loaded["core"][section_id], loaded[dataset][section_id])
            counts = {status: sum(change["status"] == status for change in changes)
                      for status in ("added", "modified", "removed")}
            sections.append({"id": section_id, "label": label, "page": page,
                             "sources": {"core": sources["core"][section_id],
                                         dataset: sources[dataset][section_id]},
                             "counts": counts, "changes": changes})
        report["comparisons"][dataset] = {"sections": sections}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", nargs="?", type=Path, default=Path(__file__).resolve().parents[2] / "ptu")
    args = parser.parse_args()
    report = build_report(args.site.resolve())
    # Deterministic output: a deploy without data changes creates no extra commit.
    output = args.site / "data" / "changelog.min.json"
    content = json.dumps(report, ensure_ascii=False, separators=(",", ":")) + "\n"
    if not output.exists() or output.read_text(encoding="utf-8") != content:
        output.write_text(content, encoding="utf-8")
    for dataset, comparison in report["comparisons"].items():
        totals = {status: sum(section["counts"][status] for section in comparison["sections"])
                  for status in ("added", "modified", "removed")}
        print(f"{dataset} vs core: {totals}")
    print(f"Changelog generated: {output}")


if __name__ == "__main__":
    main()
