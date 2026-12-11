#!/usr/bin/env python3
"""PostToolUse-Hook: meldet Notizen ohne brauchbares Frontmatter.

Jede Notiz im Vault trägt mindestens titel und bereich, damit Obsidian sie
richtig anzeigt und der Notebook Navigator den Anzeigenamen findet.
"""
import json
import os
import sys
from pathlib import Path

AUSGENOMMEN = {".claude", ".obsidian", ".git", "command-center", "node_modules"}
DATEIEN_AUSGENOMMEN = {"CLAUDE.md", "README.md"}


def main() -> int:
    try:
        daten = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0

    eingabe = daten.get("tool_input") or {}
    pfad = eingabe.get("file_path")
    if not pfad or not pfad.endswith(".md"):
        return 0

    wurzel = Path(os.environ.get("CLAUDE_PROJECT_DIR", daten.get("cwd") or ".")).resolve()
    try:
        ziel = Path(pfad).resolve()
        rel = ziel.relative_to(wurzel)
    except (ValueError, OSError):
        return 0

    if not rel.parts or rel.parts[0] in AUSGENOMMEN or rel.name in DATEIEN_AUSGENOMMEN:
        return 0
    if not ziel.is_file():
        return 0

    text = ziel.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        print(
            f"{rel} hat kein Frontmatter. Jede Notiz im Vault braucht mindestens "
            "titel und bereich. Vorlagen liegen in Vorlagen/.",
            file=sys.stderr,
        )
        return 2

    kopf = text.split("---", 2)
    if len(kopf) < 3:
        print(f"{rel}: Frontmatter ist nicht geschlossen, es fehlt die zweite Zeile ---.", file=sys.stderr)
        return 2

    fehlend = [f for f in ("titel:", "bereich:") if f not in kopf[1]]
    if fehlend:
        print(
            f"{rel}: im Frontmatter fehlt {' und '.join(f.rstrip(':') for f in fehlend)}.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
