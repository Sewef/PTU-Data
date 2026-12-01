#!/usr/bin/env python3
"""Build a conservative PokeAPI item -> PTU community item index.

Run: python py/pokeapi/items/build_item_index.py [--refresh]
The API list is cached locally; --refresh fetches it again. Neither the cache
nor the generated index modifies the PTU data. Ambiguous names remain unmapped.
Index values are PTU names, lists of names for explicit multiple matches, or null.
"""

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
API_URL = "https://pokeapi.co/api/v2/item/?limit=2000"
DEFAULT_ITEMS = ROOT / "ptu/data/items/items_community.json"
DEFAULT_CACHE = HERE / "pokeapi_items_cache.json"
DEFAULT_OUTPUT = HERE / "item_index.json"

# Explicit equivalences only. Values must be names in items_community.json.
ALIASES = {
    "poke-ball": "Basic Ball",
    "x-defense": "X Defend",
    "x-sp-atk": "X Special",
    "x-sp-def": "X Sp. Def",
    "guard-spec": "Guard Spec",
}

# Some PokeAPI items deliberately correspond to several PTU records.
MULTIPLE_ALIASES = {
    "energy-root": ["Energy Root", "Energy Root*"],
}


def normalized(value):
    value = unicodedata.normalize("NFKD", value.casefold())
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]", "", value)


def community_items(data):
    """Collect named records and their paths, including duplicate names."""
    found = []

    def visit(value, path):
        if isinstance(value, dict):
            if isinstance(value.get("Name"), str):
                found.append({"name": value["Name"], "path": path})
            for key, child in value.items():
                if isinstance(child, (dict, list)):
                    visit(child, path + [key])
        elif isinstance(value, list):
            for index, child in enumerate(value):
                visit(child, path + [index])

    visit(data, [])
    return found


def read_api_items(cache, refresh):
    if cache.exists() and not refresh:
        return json.loads(cache.read_text(encoding="utf-8"))

    items, url, visited = [], API_URL, set()
    while url:
        if url in visited:
            raise ValueError("PokeAPI pagination contains a cycle")
        visited.add(url)
        request = Request(url, headers={"User-Agent": "PTU-Data-item-index/1.0"})
        with urlopen(request, timeout=30) as response:
            page = json.load(response)
        items.extend(page["results"])
        url = page["next"]
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return items


def build_index(api_items, local_items):
    by_key = defaultdict(list)
    by_name = defaultdict(list)
    for item in local_items:
        by_key[normalized(item["name"])].append(item)
        by_name[item["name"]].append(item)

    index, ambiguous, matched_paths = {}, {}, set()
    for api in api_items:
        name = api["name"]
        if name in MULTIPLE_ALIASES:
            names = MULTIPLE_ALIASES[name]
            candidates = [item for local_name in names for item in by_name.get(local_name, [])]
            if all(local_name in by_name for local_name in names):
                index[name] = names
                matched_paths.update(tuple(item["path"]) for item in candidates)
            else:
                index[name] = None
            continue
        candidates = by_name.get(ALIASES[name], []) if name in ALIASES else by_key.get(normalized(name), [])
        names = sorted({item["name"] for item in candidates})
        if len(names) > 1:
            ambiguous[name] = names
            index[name] = None
        elif names:
            index[name] = names[0]
            matched_paths.update(tuple(item["path"]) for item in candidates)
        else:
            index[name] = None

    # Record missing aliases separately so a typo cannot silently create a match.
    invalid_aliases = {key: value for key, value in ALIASES.items() if value not in by_name}
    invalid_aliases.update({key: names for key, names in MULTIPLE_ALIASES.items()
                            if any(name not in by_name for name in names)})
    return {
        "index": dict(sorted(index.items())),
        "ambiguous": dict(sorted(ambiguous.items())),
        "unmatched_community_items": [item for item in local_items if tuple(item["path"]) not in matched_paths],
        "invalid_aliases": invalid_aliases,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--items", type=Path, default=DEFAULT_ITEMS, help="PTU community JSON")
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE, help="cached PokeAPI list")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="generated JSON index")
    parser.add_argument("--refresh", action="store_true", help="download the PokeAPI list again")
    args = parser.parse_args()
    try:
        local = community_items(json.loads(args.items.read_text(encoding="utf-8")))
        api = read_api_items(args.cache, args.refresh)
        result = build_index(api, local)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, URLError, ValueError, KeyError, TypeError) as exc:
        print(f"Unable to build item index: {exc}", file=sys.stderr)
        return 1
    matched = sum(value is not None for value in result["index"].values())
    print(f"PokeAPI: {len(api)} items; matched: {matched}; ambiguous: {len(result['ambiguous'])}; "
          f"unmatched PTU records: {len(result['unmatched_community_items'])}")
    print(f"Index: {args.output}")
    if result["ambiguous"]:
        print("Ambiguous matches:")
        for name, candidates in result["ambiguous"].items():
            print(f"  {name}: {', '.join(candidates)}")
    if result["invalid_aliases"]:
        print(f"Invalid aliases: {result['invalid_aliases']}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
