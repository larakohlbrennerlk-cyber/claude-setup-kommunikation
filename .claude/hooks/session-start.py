#!/usr/bin/env python3
"""SessionStart-Hook: weist auf die Einrichtung hin, solange sie fehlt.

Steht in .claude/regeln/ueber-mich.md noch `status: nicht-eingerichtet`, ist das
Setup nicht auf die Person zugeschnitten. Der Hinweis erscheint dann zu Beginn
jeder Session.
"""
import os
import sys
from pathlib import Path


def main() -> int:
    wurzel = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()
    datei = wurzel / ".claude" / "regeln" / "ueber-mich.md"
    try:
        text = datei.read_text(encoding="utf-8")
    except OSError:
        print(
            "Hinweis: .claude/regeln/ueber-mich.md fehlt. Ohne dieses Profil kennt Claude die Person "
            "nicht. Schlage /start vor."
        )
        return 0

    kopf = text.split("---", 2)[1] if text.startswith("---") and text.count("---") >= 2 else ""
    if "status: nicht-eingerichtet" in kopf:
        print(
            "Hinweis: Das Setup ist noch nicht eingerichtet (ueber-mich.md steht auf "
            "nicht-eingerichtet). Weise die Person in der ersten Antwort auf /start hin "
            "und erfinde keine Angaben zu ihr oder ihren Marken."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
