#!/usr/bin/env python3
"""Draw the pictures of BUILDER's docs on publishing an app (/vpnhood-builder/docs/): a hero for each page and a board for each
section that explains something.

Writes `assets/images/vpnhood-builder/docs/<name>.svg`. THOSE FILES ARE GENERATED: edit the drawings in tools/publish_art/ and
run this again, then tools/make-light-art.py, which makes each one's light version.

    python tools/make-publish-art.py                 # all of them
    python tools/make-publish-art.py hub laws        # those whose names begin so

Every drawing follows one thing, your VPN app's icon, and tells what happens to it: the page's own point, drawn where it
happens. A drawing holds no words, only what is the same in every language (a file's ending, a sum, a rule's number).
A board stands at 288 px beside its words, so its lines are heavy and its parts are few.
"""
import importlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
MODULES = ("heroes", "hub", "duns", "countries", "laws", "google", "apple", "galaxy", "microsoft", "website", "routers")


def main() -> int:
    wanted, count = sys.argv[1:], 0
    for module in MODULES:
        path = pathlib.Path(__file__).resolve().parent / "publish_art" / f"{module}.py"
        if not path.exists():
            continue
        for draw in importlib.import_module(f"publish_art.{module}").ALL:
            board = draw()
            if wanted and not any(board.name.startswith(w) for w in wanted):
                continue
            board.save()
            count += 1
    print(f"{count} drawings")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
