#!/usr/bin/env python3
"""Build the HTML partial registry."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="dist")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    out = Path(args.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    manifest = {"version": (root / "VERSION").read_text().strip(), "files": {}}
    for path in sorted((root / "src").rglob("*.html")):
        rel = path.relative_to(root / "src")
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
        manifest["files"][str(rel)] = hashlib.sha256(path.read_bytes()).hexdigest()
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"built {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
