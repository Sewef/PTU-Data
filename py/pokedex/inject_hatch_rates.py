"""Import explicit Average Hatch Rate values from the four official Pokédex PDFs.

Only entries that actually contain a hatch rate in the PDF are updated; rates
are not inferred for evolutions. Run from the repository root with PyPDF2.
"""
import json
import re
import unicodedata
from pathlib import Path

from PyPDF2 import PdfReader

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "core": "1-6G Pokedex_Playtest105Plus.pdf",
    "7g": "Ultra AlolaDex 1.05.pdf",
    "8g": "GalarDex + Armor_Crown.pdf",
    "8g_hisui": "HisuiDex.pdf",
}
ALIASES = {
    "shayminlandforme": "shaymin", "zygarde": "zygardeold",
    "rowlett": "rowlet", "oricoro": "oricorio",
    "growlithehisuian": "growlithehisui", "voltorbhisuian": "voltorbhisui",
    "qwilfishhisuian": "qwilfishhisui", "zoruahisuian": "zoruahisui",
}

def normalize(value):
    value = unicodedata.normalize("NFKD", value.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", value)

def extract(path):
    rates = {}
    for number, page in enumerate(PdfReader(str(path)).pages, 1):
        text = page.extract_text() or ""
        matches = list(re.finditer(r"Average\s+Hatch\s+Rate\s*:\s*(\d+)\s*Da\s*ys\b", text, re.I))
        if not matches:
            continue
        if len(matches) != 1:
            raise ValueError(f"Multiple hatch rates on {path.name}, page {number}")
        name = normalize(re.sub(r"^\d+", "", text.splitlines()[0]).strip())
        name = ALIASES.get(name, name)
        if not name or name in rates:
            raise ValueError(f"Missing or duplicate species on {path.name}, page {number}: {name}")
        rates[name] = f"{matches[0].group(1)} Days"
    return rates

def update(data, rates, path):
    lookup = {}
    for pokemon in data:
        name = normalize(pokemon["Species"] + " " + (pokemon.get("Form") or ""))
        if name in lookup:
            raise ValueError(f"Duplicate species {name} in {path}")
        lookup[name] = pokemon
    missing = rates.keys() - lookup.keys()
    if missing:
        raise ValueError(f"Unmatched species in {path}: {sorted(missing)}")
    for name, value in rates.items():
        pokemon = lookup[name]
        info = pokemon.get("Other Information", {})
        egg_keys = [key for key in info if key.lower() in ("egg group", "egg groups")]
        if len(egg_keys) != 1:
            raise ValueError(f"Expected one Egg Groups field for {name} in {path}")
        updated = {}
        for key, old in info.items():
            if key == "Average Hatch Rate":
                continue
            updated[key] = old
            if key == egg_keys[0]:
                updated["Average Hatch Rate"] = value
        pokemon["Other Information"] = updated

if __name__ == "__main__":
    for dex, pdf in SOURCES.items():
        rates = extract(ROOT / "py" / "pdf" / pdf)
        for edition in ("core", "homebrew", "community"):
            path = ROOT / "ptu" / "data" / "pokedex" / edition / f"pokedex_{dex}.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            update(data, rates, path)
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            path.with_name(path.stem + ".min.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"{edition}/{dex}: {len(rates)} entries")
