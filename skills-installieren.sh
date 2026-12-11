#!/usr/bin/env bash
# Holt öffentliche Skills aus ihren Quellrepos nach .claude/skills/.
# Quellen, Lizenzen und Zweck: .claude/skills/SOURCES.md
# Aufruf: ./skills-installieren.sh          (zeigt die Liste und fragt nach)
#         ./skills-installieren.sh --ja     (ohne Rückfrage)
#         ./skills-installieren.sh --liste  (nur anzeigen)
# Es wird immer der aktuelle Stand des Standard-Branches geholt, nicht ein fester Commit.
# Der geholte Commit steht danach in .claude/skills/INSTALLIERT.txt. Lies neue Skills,
# bevor du sie benutzt: ein Skill ist eine Anweisung an Claude.
set -euo pipefail

ZIEL="$(cd "$(dirname "$0")" && pwd)/.claude/skills"
LOG="$ZIEL/INSTALLIERT.txt"

# Format: Repo | Skills (Leerzeichen getrennt) | Lizenz
QUELLEN=(
  "mattpocock/skills|grill-me grilling|MIT"
  "cofoundy/brand-skills|naming brand-identity|MIT"
  "nextlevelbuilder/ui-ux-pro-max-skill|brand banner-design|MIT"
  "rampstackco/claude-skills|logo-design|MIT"
  "zarazhangrui/frontend-slides|frontend-slides|MIT"
  "pbakaus/impeccable|impeccable|Apache-2.0"
)

liste() {
  echo "Diese öffentlichen Skills werden geholt:"
  for q in "${QUELLEN[@]}"; do
    IFS='|' read -r repo skills lizenz <<<"$q"
    printf '  %-40s %-40s %s\n' "github.com/$repo" "$skills" "$lizenz"
  done
}

liste
[ "${1:-}" = "--liste" ] && exit 0
if [ "${1:-}" != "--ja" ]; then
  read -r -p "Jetzt von GitHub holen? [j/N] " antwort
  case "$antwort" in j|J|ja|Ja) ;; *) echo "Abgebrochen."; exit 0 ;; esac
fi

command -v git >/dev/null || { echo "git fehlt."; exit 1; }
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$ZIEL"
{ echo "# Installiert am $(date +%F) mit skills-installieren.sh"; } > "$LOG"
fehler=0

for q in "${QUELLEN[@]}"; do
  IFS='|' read -r repo skills lizenz <<<"$q"
  dir="$TMP/$(echo "$repo" | tr '/' '_')"
  if ! git clone --quiet --depth 1 "https://github.com/$repo.git" "$dir" 2>/dev/null; then
    echo "NICHT GEHOLT: $repo (Netzwerk oder Repo nicht erreichbar)"
    fehler=1; continue
  fi
  commit="$(git -C "$dir" rev-parse --short HEAD)"
  for s in $skills; do
    # Bei mehreren Treffern gilt der mit dem kürzesten Pfad.
    quelle="$(find "$dir" -type d -name "$s" -not -path '*/.git/*' -exec test -f '{}/SKILL.md' ';' -print \
      | awk '{ print length($0) "\t" $0 }' | sort -n | head -n 1 | cut -f2- || true)"
    if [ -z "$quelle" ]; then
      echo "NICHT GEFUNDEN: $s in $repo"; fehler=1; continue
    fi
    rm -rf "$ZIEL/$s"
    cp -R "$quelle" "$ZIEL/$s"
    [ -f "$ZIEL/$s/LICENSE" ] || { [ -f "$dir/LICENSE" ] && cp "$dir/LICENSE" "$ZIEL/$s/LICENSE"; } || true
    echo "$s  <-  github.com/$repo @ $commit  ($lizenz)" | tee -a "$LOG"
  done
done

[ "$fehler" -eq 0 ] && echo "Fertig." || echo "Fertig, mit Fehlern (siehe oben)."
exit "$fehler"
