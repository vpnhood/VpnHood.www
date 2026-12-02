"""Writes _data/manager_shots.yml: the size in pixels of each picture of the MANAGER console in
assets/images/vpnhood-manager/docs/ (English) and its <lang>/ folders, which
_includes/manager-shot.html reads. Each picture is drawn at twice the size it is shown.

    python tools/manager-shot-sizes.py           # write the file
    python tools/manager-shot-sizes.py --check   # exit 1 if it is out of date

Run from the repo root after adding or retaking a picture. Needs Pillow.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "assets/images/vpnhood-manager/docs"
DATA = ROOT / "_data/manager_shots.yml"


def build() -> str:
    sizes: dict[str, dict[str, tuple[int, int]]] = {}
    for picture in sorted(FOLDER.glob("*.webp")):
        with Image.open(picture) as im:
            sizes.setdefault(picture.stem, {})["en"] = im.size
    for lang_folder in sorted(p for p in FOLDER.iterdir() if p.is_dir()):
        for picture in sorted(lang_folder.glob("*.webp")):
            if picture.stem not in sizes:
                sys.exit(f"{picture.relative_to(ROOT)} has no English picture")
            with Image.open(picture) as im:
                sizes[picture.stem][lang_folder.name] = im.size
    lines = [
        "# Written by tools/manager-shot-sizes.py: never edit by hand.",
        "# The size in pixels of each picture of the MANAGER console in assets/images/vpnhood-manager/docs/",
        "# (English) and its <lang>/ folders: each is drawn at twice the size it is shown.",
        "# _includes/manager-shot.html reads it, and a language with no picture of its own gets the English one.",
    ]
    for name, langs in sizes.items():
        lines.append(f"{name}:")
        lines += [f"  {lang}: [{w}, {h}]" for lang, (w, h) in langs.items()]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build()
    if "--check" in sys.argv[1:]:
        current = DATA.read_text(encoding="utf-8") if DATA.exists() else ""
        if current != text:
            sys.exit(f"{DATA.relative_to(ROOT)} is out of date: run tools/manager-shot-sizes.py")
        print("manager shot sizes up to date")
        return
    DATA.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {DATA.relative_to(ROOT)}: {text.count(chr(10)) - 4} lines")


if __name__ == "__main__":
    main()
