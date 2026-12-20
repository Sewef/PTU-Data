"""Extract the original feature/edge text and compare it with current Homebrew data.

Run from any directory. Only the two generated Markdown reports are written.
"""

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ORIGINAL = HERE / "PTU 1.05 Editation.md"
EXTRACT = HERE / "PTU 1.05 Editation - Features and Edges.md"
REPORT = HERE / "Features and Edges - Original vs Current.md"


def plain(text):
    text = re.sub(r"\[\[[^:\]]+:([^\]]+)\]\](?:\(([^)]*)\))?",
                  lambda m: m[2] or m[1], str(text))
    text = re.sub(r"\\([^\w])", r"\1", text).replace("**", "")
    return unicodedata.normalize("NFKC", text)


def identity(text):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", plain(text))
                  .encode("ascii", "ignore").decode().lower())


def normalized(text):
    text = plain(text).translate(str.maketrans({"’": "'", "‘": "'", "“": '"',
                                               "”": '"', "–": "-", "—": "-"}))
    text = re.sub(r"(?m)^\s*(?:[•»*]|-\s)\s*", "", text)
    text = re.sub(r"\s*\[", "[", text)
    text = re.sub(r"\]\s*", "]", text)
    text = re.sub(r"\bpokemon\b", "pokémon", text, flags=re.I)
    text = re.sub(r"\bpoke ball\b", "poké ball", text, flags=re.I)
    text = re.sub(r"\s*([(),.;:])\s*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip().rstrip(".").lower()


def load_current():
    index = {"Feature": defaultdict(list), "Edge": defaultdict(list)}
    features = json.loads((ROOT / "ptu/data/features/features_homebrew.json").read_text(encoding="utf-8"))

    def walk(value, path):
        if isinstance(value, dict):
            if "Name" in value:
                path = path + (value["Name"],)
                # Exclude class/branch wrappers; keep nested recipes and techniques.
                if any(k in value for k in ("Effect", "Description", "Prerequisites", "Frequency", "Contest Effect")):
                    index["Feature"][identity(value["Name"])].append((path, value))
            for key, child in value.items():
                if isinstance(child, (dict, list)):
                    walk(child, path)
        elif isinstance(value, list):
            for child in value:
                walk(child, path)

    for value in features.values():
        walk(value, ())
    edges = json.loads((ROOT / "ptu/data/edges/edges_homebrew.json").read_text(encoding="utf-8"))
    for name, value in edges.items():
        index["Edge"][identity(name)].append(((name,), dict(Name=name, **value)))
    return index


def regions(source):
    def section(start, end):
        a = source.index(start)
        b = source.index(end, a)
        return a, source[a:b].rstrip()

    # Include the one complete feature in Small Changes; the surrounding prose
    # is commentary about classes, rather than full feature definitions.
    a = source.index("Corrupt Blood  ")
    b = source.index("# **PATCH NOTES**", a)
    return [
        ("Feature", a, "# Small Changes — Corrupt Blood\n\n" + source[a:b].rstrip(), a),
        ("Feature", *section("# **CORE CLASSES**", "# **Arcane Weapon Moves**"), None),
        ("Edge", *section("# **New/Altered Edges**", "# **New/Altered General Features**"), None),
        ("Feature", *section("# **New/Altered General Features**", "# **New Books**"), None),
    ]


def parse_fields(body):
    fields = {}
    active = None
    for line in body.splitlines():
        line = plain(line).strip()
        if not line:
            continue
        if re.fullmatch(r"(?:\[[^\]]+\]\s*)+", line):
            fields["Tags"] = fields.get("Tags", "") + line
            active = None
            continue
        match = re.match(r"^([A-Za-z][A-Za-z0-9 ()/+\-–—]*):\s*(.*)", line)
        if match:
            key, value = match.groups()
            if key == "Prerequisites" and key in fields:
                key = "Prerequisites (alternative)"
            fields[key] = value
            active = key
        elif active is None and (line == "Static" or re.match(
                r"^(?:At[- ]Will|Scene|Daily|Bind |\d+ AP|X AP|One Time)", line)):
            fields["Frequency"] = line
        elif active:
            # A bare frequency follows the prerequisites in the original.
            if "Prerequisites" in active and (line == "Static" or re.match(
                    r"^(?:At[- ]Will|Scene|Daily|Bind |\d+ AP|X AP|One Time)", line)):
                fields["Frequency"] = line
                active = None
            else:
                fields[active] += "\n" + line
    return fields


def parse_records(text, kind, offset, source, index):
    records = []
    context = "General"
    pending = None
    support = []
    for match in re.finditer(r"\S[\s\S]*?(?=\n\s*\n|\Z)", text):
        block = match.group().strip()
        if block.startswith("#"):
            if pending:
                records.append(pending)
                pending = None
            context = plain(block).lstrip("# ")
            continue
        lines = [line.strip() for line in block.splitlines()]
        # Some subheadings share a paragraph with the following record title.
        while len(lines) > 1 and (plain(lines[0]).endswith(" Expert")
                and identity(lines[0]) not in index[kind]
                or plain(lines[0]) in ("Fashionista Recipes", "Rank 1 Power Manipulations",
                                      "Rank 2 Power Manipulations", "Innovation Move Templates")):
            lines.pop(0)
        title = re.sub(r"\s*\[[^\]]*\]", "", plain(lines[0])).strip()
        candidate = (not title.startswith(("|", "*", "•", "Note:", "("))
                     and (any("Prerequisites:" in plain(line) for line in lines[1:])
                          or any(re.match(r"(?:Effect|Contest Effect):", plain(line)) for line in lines[1:])))
        if candidate:
            if pending:
                records.append(pending)
            line = source[:offset + match.start()].count("\n") + 1
            inline_tags = "".join(re.findall(r"\[[^\]]+\]", plain(lines[0])))
            pending = dict(kind=kind, name=title, context=context,
                           line=line, body="\n".join(([inline_tags] if inline_tags else []) + lines[1:]))
        elif pending and not block.startswith("|"):
            pending["body"] += "\n\n" + block
        elif block.startswith("|"):
            parent = pending
            if pending and context != "Chronicler":
                records.append(pending)
                pending = None
            for row in block.splitlines():
                cells = [plain(cell).strip() for cell in row.strip().strip("|").split("|")]
                if len(cells) != 2 or re.fullmatch(r"[:\- ]+", cells[0]):
                    continue
                if context == "Chronicler" and parent:
                    parent["body"] += "\n" + cells[0] + ": " + cells[1]
                    continue
                title = re.sub(r"\s+Static$", "", cells[0]).strip()
                effect = re.sub(r"^Effect:\s*", "", cells[1])
                if context == "Survivalist":
                    title += " Terrain"
                    body = "Static\nEffect: " + effect
                elif context == "Oracle":
                    body = effect.replace(" Effect:", "\nEffect:")
                else:
                    support.append((context, row))
                    continue
                records.append(dict(kind=kind, name=title, context=context,
                                    line=source[:offset + match.start()].count("\n") + 1
                                    + block.splitlines().index(row),
                                    body=body))
    if pending:
        records.append(pending)
    return records, support


def quote(text):
    return "\n".join("> " + line for line in (plain(text).strip() or "(absent)").splitlines())


def main():
    source = ORIGINAL.read_text(encoding="utf-8")
    index = load_current()
    # Hobbyist eligibility is now expressed in Dilettante's explicit lists.
    dilettante = index["Feature"][identity("Dilettante")][0][1]
    hobbyist_entries = {
        ("Feature" if kind == "feature" else "Edge", identity(name))
        for kind, name in re.findall(r"\[\[(feature|edge):([^\]]+)\]\]",
                                     dilettante.get("Homebrew", ""))
    }
    extracted = ["# Original Editation — Features and Edges", "",
                 "Extracted from [PTU 1.05 Editation.md](PTU%201.05%20Editation.md). "
                 "This is the old original text, not the current rules. The source is unchanged.", "",
                 "Includes complete class sections, general features, edges, and their embedded "
                 "recipes, templates, techniques, and terrain table. Excludes patch-note commentary, "
                 "standalone weapon moves, abilities, statuses, books, and altered moves.", ""]
    records, support = [], []
    for kind, offset, text, small_offset in regions(source):
        extracted.extend([text, ""])
        if small_offset is not None:
            text = source[small_offset:source.index("# **PATCH NOTES**", small_offset)].rstrip()
        found, extra = parse_records(text, kind, offset, source, index)
        if small_offset is not None:
            for record in found:
                record["context"] = "Miasmic (Small Changes)"
        records.extend(found)
        support.extend(extra)
    EXTRACT.write_text("\n".join(extracted).rstrip() + "\n", encoding="utf-8")

    changed, unchanged, missing = [], [], []
    matched_paths = set()
    for record in records:
        matches = index[record["kind"]].get(identity(record["name"]), [])
        if len(matches) > 1:
            contextual = [m for m in matches if identity(record["context"]) in map(identity, m[0])]
            if contextual:
                matches = contextual
        if not matches:
            missing.append(record)
            continue
        old_fields = parse_fields(record["body"])
        for path, current in matches:
            matched_paths.add((record["kind"], path))
            current_fields = {k: v for k, v in current.items()
                              if isinstance(v, (str, int, float)) and k not in
                              ("Name", "Source", "source", "Category", "category")}
            # Match field labels that differ only by typographic punctuation.
            key_map = {normalized(key): key for key in current_fields}
            old_fields = {key_map.get(normalized(key), key): value for key, value in old_fields.items()}
            if "Description" in current_fields and "Effect" in old_fields and "Effect" not in current_fields:
                current_fields["Effect"] = current_fields.pop("Description")
            differences = [(key, old_fields.get(key, ""), current_fields.get(key, ""))
                           for key in dict.fromkeys([*old_fields, *current_fields])
                           if normalized(old_fields.get(key, "")) != normalized(current_fields.get(key, ""))]
            if (record["kind"], identity(record["name"])) in hobbyist_entries:
                differences = [(key, old, new) for key, old, new in differences
                               if key != "Tags" or normalized(old.replace("[Hobbyist]", ""))
                               != normalized(new.replace("[Hobbyist]", ""))]
            result = (record, path, differences)
            (changed if differences else unchanged).append(result)

    report = ["# Features and Edges — Original vs Current", "",
              "**Old:** [original Editation document](PTU%201.05%20Editation.md); "
              "[feature and edge extract](PTU%201.05%20Editation%20-%20Features%20and%20Edges.md).", "",
              "**Current:** [features_homebrew.json](../../ptu/data/features/features_homebrew.json) "
              "and [edges_homebrew.json](../../ptu/data/edges/edges_homebrew.json). "
              "The JSON is authoritative for this comparison; neither dataset was modified.", "",
              "This is a wording/field comparison, not a balance assessment. Reference tokens are "
              "compared by displayed label. Markdown escapes, bold, Unicode composition, case, "
              "whitespace, bullet markers, Pokémon/Pokemon and Poké Ball/Poke Ball spelling, "
              "punctuation spacing, terminal full stops, and typographic quote/dash differences are ignored. "
              "Effect and Description are treated as the same field for edges. Tags, costs, "
              "prerequisites, frequency, triggers, targets, and rule text are compared. JSON source "
              "and category metadata are excluded because the old text does not supply them.", "",
              "The old [Hobbyist] tag is redundant for entries explicitly included in "
              "Dilettante's current Homebrew lists. Its absence is treated as an intentional "
              "representation change for those entries; other tag differences remain visible.", "",
              "Class wrappers are excluded; named recipes, move templates, terrain talents, and Power Manipulations are included. "
              "Terrain table rows are matched to their current named talents; the table's Static "
              "frequency is applied to all its rows, including the two without a printed frequency. "
              "Shared Style Expert definitions are compared separately against each current branch. "
              "Branch expansion and wording changes can therefore appear even when their meaning "
              "is equivalent. A missing name is a review item, not proof that a rule was removed.", "",
              "## Coverage", "", "| Kind | Original named blocks | Changed current matches | Same after normalization | Unmatched old blocks |",
              "| --- | ---: | ---: | ---: | ---: |"]
    for kind in ("Feature", "Edge"):
        report.append(f"| {kind} | {sum(r['kind'] == kind for r in records)} | "
                      f"{sum(r[0]['kind'] == kind for r in changed)} | "
                      f"{sum(r[0]['kind'] == kind for r in unchanged)} | "
                      f"{sum(r['kind'] == kind for r in missing)} |")
    report.extend(["", "## Review highlights", "",
                   "These are differences to review, not instructions to restore the old wording.", "",
                   "- **Field placement:** Vim and Vigor's original Target appears as Trigger "
                   "in the JSON; Sage's Benediction's original Trigger appears as Target. "
                   "Check these as possible field-mapping errors.",
                   "- **Hobbyist — intentional:** eligibility for the formerly tagged edges and "
                   "features is now listed in Dilettante's Homebrew field. Missing redundant "
                   "[Hobbyist] tags are excluded from the differences for those listed entries.",
                   "- **Arcane weapon tiers:** the original's separate Arcane Weapon Moves "
                   "section explicitly uses Adept/Master and explains that it aligns arcane and "
                   "ordinary weapons. Soul Investment uses Adept/Master in both the original "
                   "and current data. Expanded Repertoire's current text specifies Novice Arcane, "
                   "whereas the original says ‘Adept Weapon or Arcane Weapon Move’. "
                   "The original tier change was intentional; deciding which system the current "
                   "rules should use requires checking the current weapon-move rules.",
                   "- **Rainbow Gem:** the original includes an item block among Artificer "
                   "features. It has no named counterpart in the two requested JSON files. "
                   "This comparison does not search the item dataset.", "",
                   "## Previously reported clauses", ""])
    for name, clause in [
        ("Corrupt Blood", "treated as if you were Poison-Type"),
        ("Surefooted – Mountain Terrain", "+5 Damage Reduction against Groundsource attacks"),
    ]:
        present = any(clause in entry.get("Effect", "")
                      for _, entry in index["Feature"].get(identity(name), []))
        report.append(f"- **{name}:** the previously reported clause is "
                      f"{'present in' if present else 'absent from'} the current JSON.")
    report.extend(["",
                   "## Changed-entry index", "",
                   "| Kind | Current entry | Different fields | Old block line |",
                   "| --- | --- | --- | ---: |"])
    for record, path, differences in changed:
        heading = f"{record['kind']}: {' / '.join(path)}"
        anchor = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        report.append(f"| {record['kind']} | [{' / '.join(path)}](#{anchor}) | "
                      f"{', '.join(key for key, _, _ in differences)} | {record['line']} |")
    report.extend(["", "## Changed entries", "",
                   "Only differing fields are shown. Old/current wording is reproduced below each field.", ""])
    for record, path, differences in changed:
        report.extend([f"### {record['kind']}: {' / '.join(path)}", "",
                       f"Old document: line {record['line']} ({record['context']}).", ""])
        for key, old, current in differences:
            report.extend([f"**{key}**", "", "Old:", "", quote(old), "",
                           "Current:", "", quote(current), ""])
    report.extend(["## Same after normalization", ""])
    report.extend(f"- {record['kind']}: {' / '.join(path)} (old line {record['line']})"
                  for record, path, _ in unchanged)
    report.extend(["", "## Unmatched original blocks", "",
                   "These can be supporting material rather than standalone features; no automatic rename is assumed.", ""])
    for record in missing:
        report.extend([f"### {record['name']} — {record['context']} (line {record['line']})", "",
                       quote(record["body"]), ""])
    if support:
        report.extend(["## Supporting tables requiring structural review", "",
                       "These original rows are preserved in the extract and are not silently "
                       "counted as unchanged.", ""])
        for context, table in support:
            report.extend([f"### {context}", "", table, ""])
    report.extend(["## Current entries outside the original named blocks", "",
                   "The original is a partial revision document. The entries below have no matched "
                   "named block in its feature/edge sections; this does not establish that they were "
                   "added later. Nested structures may instead be represented by an original table.", ""])
    for kind in ("Feature", "Edge"):
        outside = [path for entries in index[kind].values() for path, _ in entries
                   if (kind, path) not in matched_paths]
        report.extend([f"### {kind}s ({len(outside)})", ""])
        report.extend(f"- {' / '.join(path)}" for path in outside)
        report.append("")
    REPORT.write_text("\n".join(report).rstrip() + "\n", encoding="utf-8")
    print(f"Extract: {EXTRACT.name}")
    print(f"Report: {REPORT.name}")
    print(f"Original blocks: {len(records)}; changed matches: {len(changed)}; "
          f"same: {len(unchanged)}; unmatched: {len(missing)}")
    for record in missing:
        print(f"Unmatched: {record['name']} ({record['context']}, line {record['line']})")


if __name__ == "__main__":
    main()
