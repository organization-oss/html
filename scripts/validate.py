#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

FORBIDDEN = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".css"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    root = Path(ap.parse_args().root)
    bad = [p for p in root.rglob("*") if p.is_file() and p.suffix in FORBIDDEN and ".git" not in p.parts]
    if bad:
        print("forbidden files: " + ", ".join(str(p) for p in bad), file=sys.stderr)
        return 1
    pages = sorted((root / "src").rglob("*.html"))
    if not pages:
        print("no HTML files", file=sys.stderr)
        return 1
    for path in pages:
        text = path.read_text(encoding="utf-8")
        if path.parent == root / "src" and "<!doctype html>" not in text.lower():
            print(f"{path}: missing doctype", file=sys.stderr)
            return 1
        if "<script" in text.lower():
            print(f"{path}: scripts are not allowed", file=sys.stderr)
            return 1
        if text.count("<") != text.count(">"):
            print(f"{path}: unbalanced angle brackets", file=sys.stderr)
            return 1
    print(f"html validation ok ({len(pages)} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
