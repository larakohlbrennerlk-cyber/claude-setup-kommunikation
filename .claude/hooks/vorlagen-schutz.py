#!/usr/bin/env python3
"""PreToolUse-Hook: verhindert Änderungen an Vorlagen/.

Die Dateien in Vorlagen/ sind die Grundlage für jede neue Notiz. Wer sie
ändert, ändert rückwirkend alles, was daraus entsteht. Der Hook blockiert
den Schreibzugriff und sagt, was stattdessen zu tun ist.
"""
import json
import os
import sys
from pathlib import Path


def main() -> int:
    try:
        daten = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0

    eingabe = daten.get("tool_input") or {}
    pfad = eingabe.get("file_path") or eingabe.get("notebook_path")
    if not pfad:
        return 0

    wurzel = Path(os.environ.get("CLAUDE_PROJECT_DIR", daten.get("cwd") or ".")).resolve()
    try:
        ziel = Path(pfad).resolve()
        rel = ziel.relative_to(wurzel)
    except (ValueError, OSError):
        return 0

    if rel.parts and rel.parts[0] == "Vorlagen":
        print(
            f"Blockiert: {rel} liegt in Vorlagen/. Die Vorlagen sind die Grundlage "
            "für neue Notizen und werden nicht verändert. Leg stattdessen eine "
            "Notiz aus der Vorlage an. Soll die Vorlage selbst geändert werden, "
            "frag die Person zuerst.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
