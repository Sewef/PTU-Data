#!/usr/bin/env python3
"""Download PokeAPI sprites for matched PTU items.

Run after build_item_index.py. Existing sprites and cached API responses are
reused; --refresh requests the item metadata and images again.
TM/HM sprites use the type of the move named in the PTU item data.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEFAULT_DIR = ROOT / "ptu/img/items"
DEFAULT_MOVES = ROOT / "ptu/data/moves/moves_community.json"


def filename(name):
    name = unicodedata.normalize("NFKD", name.casefold()).replace("*", " star ")
    name = "".join(c for c in name if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", name).strip("-") + ".png"


def download(url):
    request = Request(url, headers={"User-Agent": "PTU-Data-item-images/1.0"})
    with urlopen(request, timeout=30) as response:
        return response.read()


def move_key(name):
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", name.casefold()))


def machine_sprite_url(api_name, ptu_name, default_url, moves):
    match = re.fullmatch(r"(tm|hm)\d+", api_name)
    if not match:
        return default_url
    name = re.sub(r"^[a-zA-Z]*\d+\s*-\s*", "", ptu_name)
    types = moves.get(move_key(name), set())
    if len(types) != 1:
        raise ValueError(f"Cannot determine a unique PTU move type for {ptu_name!r}")
    move_type = next(iter(types)).lower()
    url, count = re.subn(r"/(?:tm|hm)-normal\.png$", f"/{match.group(1)}-{move_type}.png", default_url)
    if count != 1:
        raise ValueError(f"Unexpected default machine sprite URL: {default_url}")
    return url


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", type=Path, default=HERE / "item_index.json")
    parser.add_argument("--cache", type=Path, default=HERE / "pokeapi_items_cache.json")
    parser.add_argument("--metadata-cache", type=Path, default=HERE / "item_metadata_cache.json")
    parser.add_argument("--output", type=Path, default=DEFAULT_DIR)
    parser.add_argument("--moves", type=Path, default=DEFAULT_MOVES, help="PTU move data for TM/HM types")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    try:
        index = json.loads(args.index.read_text(encoding="utf-8"))["index"]
        urls = {item["name"]: item["url"] for item in json.loads(args.cache.read_text(encoding="utf-8"))}
        metadata = json.loads(args.metadata_cache.read_text(encoding="utf-8")) if args.metadata_cache.exists() else {}
        moves = {}
        for name, move in json.loads(args.moves.read_text(encoding="utf-8")).items():
            if move.get("Type"):
                moves.setdefault(move_key(name), set()).add(move["Type"])
        sprite_cache_file = args.output / "sprite_sources.json"
        sprite_sources = json.loads(sprite_cache_file.read_text(encoding="utf-8")) if sprite_cache_file.exists() else {}
        next_sources, downloaded = {}, {}
        names_by_file = {}
        for names in index.values():
            for name in ([names] if isinstance(names, str) else names or []):
                target = filename(name)
                if target in names_by_file and names_by_file[target] != name:
                    raise ValueError(f"Filename collision: {name!r} and {names_by_file[target]!r}")
                names_by_file[target] = name
        args.output.mkdir(parents=True, exist_ok=True)
        manifest, errors, missing = {}, [], []
        for api_name, names in index.items():
            if not names:
                continue
            names = [names] if isinstance(names, str) else names
            try:
                if api_name not in metadata or args.refresh:
                    metadata[api_name] = {"sprites": json.loads(download(urls[api_name]))["sprites"]}
                    args.metadata_cache.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                default_url = metadata[api_name]["sprites"]["default"]
                if not default_url:
                    missing.append(api_name)
                    continue
                for name in names:
                    target = args.output / filename(name)
                    url = machine_sprite_url(api_name, name, default_url, moves)
                    if args.refresh or not target.exists() or (re.fullmatch(r"(?:tm|hm)\d+", api_name) and sprite_sources.get(name) != url):
                        if url not in downloaded:
                            downloaded[url] = download(url)
                        data = downloaded[url]
                        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
                            raise ValueError("Sprite is not a PNG image")
                        target.write_bytes(data)
                    next_sources[name] = url
                    manifest[name] = filename(name)
            except (OSError, ValueError, KeyError, TypeError) as exc:
                errors.append(f"{api_name}: {exc}")
                print(f"Failed: {errors[-1]}", file=sys.stderr)
        (args.output / "index.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        sprite_cache_file.write_text(json.dumps(next_sources, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"Images: {len(manifest)} PTU names; no default sprite: {len(missing)}; errors: {len(errors)}")
        if missing:
            print("No default sprite: " + ", ".join(missing))
        return 1 if errors else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Unable to download item images: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
