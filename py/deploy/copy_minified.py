"""Prepare a minified site, then mirror it with robocopy."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def stage_site(source, staging):
    files = [path for path in source.rglob("*") if path.is_file()]
    replacements = {}
    for path in files:
        if path.suffix not in {".js", ".css", ".json"} or path.stem.endswith(".min"):
            continue
        minified = path.with_name(f"{path.stem}.min{path.suffix}")
        if minified.is_file():
            replacements[path.relative_to(source).as_posix()] = (
                minified.relative_to(source).as_posix()
            )

    for path in files:
        relative = path.relative_to(source)
        if relative.as_posix() in replacements:
            continue
        target = staging / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = args.source.resolve()
    destination = args.destination.resolve()
    if not source.is_dir():
        parser.error(f"Source directory does not exist: {source}")
    if source == destination or source in destination.parents or destination in source.parents:
        parser.error("Source and destination must be separate directory trees.")

    with tempfile.TemporaryDirectory(prefix="ptu-deploy-") as temporary:
        staging = Path(temporary)
        stage_site(source, staging)
        # Mirroring also removes source files left by previous deployments.
        result = subprocess.run([
            "robocopy", str(staging), str(destination), "/MIR", "/R:0", "/W:0"
        ])
        return 0 if result.returncode < 8 else result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
