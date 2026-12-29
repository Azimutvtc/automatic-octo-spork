#!/usr/bin/env bash
# Installe la configuration globale dans ~/.claude sans écraser l'existant (sauvegarde horodatée).
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"; DST="$HOME/.claude"; TS=$(date +%Y%m%d-%H%M%S)
# Copie complète de ce que ce script peut toucher, pour revenir en arrière (docs/adr/0002). Les cinq dernières sont gardées.
SAUVE="$DST/backups/cabinet-$TS"
for x in agents commands hooks skills/expertise expertise CLAUDE.md settings.json; do
  if [ -e "$DST/$x" ]; then mkdir -p "$SAUVE/$(dirname "$x")"; cp -R "$DST/$x" "$SAUVE/$x"; fi
done
if [ -d "$DST/backups" ]; then find "$DST/backups" -maxdepth 1 -type d -name 'cabinet-20*' | sort -r | tail -n +6 | while read -r v; do rm -rf "$v"; done; fi
mkdir -p "$DST"/{agents/cabinet,commands,hooks,skills/expertise,expertise}
if [ -f "$DST/CLAUDE.md" ] && ! cmp -s "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; then
  cp "$DST/CLAUDE.md" "$DST/CLAUDE.md.bak-$TS"
  if ! grep -q "Directive globale permanente" "$DST/CLAUDE.md"; then
    { cat "$DST/CLAUDE.md"; echo; cat "$SRC/CLAUDE.md"; } > "$DST/CLAUDE.md.new" && mv "$DST/CLAUDE.md.new" "$DST/CLAUDE.md"
  else cp "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; fi
else cp "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; fi
# Agents fusionnés le 5 déc. 2026 (docs/adr/0001) : retirer les anciens fichiers s'ils restent d'une installation précédente.
while read -r a; do [ -n "$a" ] && rm -f "$DST/agents/$a.md"; done < "$SRC/agents-retires.txt"
cp "$SRC"/agents/*.md "$DST/agents/"; cp "$SRC"/commands/*.md "$DST/commands/"; cp "$SRC"/hooks/*.sh "$DST/hooks/"
# Cabinet d'expertise : agents, compétence, méthode. Les fiches ajoutées sur place sont gardées, celles du dépôt sont mises à jour.
cp "$SRC"/agents/cabinet/*.md "$DST/agents/cabinet/"; cp "$SRC"/skills/expertise/SKILL.md "$DST/skills/expertise/"; cp -R "$SRC"/expertise/. "$DST/expertise/"
chmod +x "$DST"/hooks/*.sh
command -v jq >/dev/null || echo "ATTENTION : jq absent, le hook secret-guard ne peut rien contrôler" >&2
if [ -f "$DST/settings.json" ]; then
  cp "$DST/settings.json" "$DST/settings.json.bak-$TS"
  # Retire toute ancienne entrée secret-guard (PreToolUse ou PostToolUse), puis ajoute la nouvelle en PreToolUse.
  jq -s '.[0] as $a | .[1].hooks.PreToolUse as $n
    | def sans: map(select(tostring | contains("secret-guard") | not));
    $a | .hooks = (($a.hooks // {})
      | .PostToolUse = ((.PostToolUse // []) | sans)
      | .PreToolUse = (((.PreToolUse // []) | sans) + $n)
      | with_entries(select(.value != [])))' \
    "$DST/settings.json" "$SRC/settings.hooks.json" > "$DST/settings.json.new" \
    && mv "$DST/settings.json.new" "$DST/settings.json" \
    || { echo "settings.json non fusionné : à vérifier manuellement" >&2; exit 1; }
else cp "$SRC/settings.hooks.json" "$DST/settings.json"; fi
bash "$SRC/tests/secret-guard.test.sh" >/dev/null || { echo "Tests du hook secret-guard en échec" >&2; exit 1; }
if command -v python3 >/dev/null; then
  python3 "$SRC/expertise/verifier.py" >/dev/null && python3 -B "$SRC/expertise/simulations/test_calculs.py" 2>/dev/null || { echo "Contrôle du cabinet d'expertise en échec" >&2; exit 1; }
else echo "ATTENTION : python3 absent, cabinet installé sans contrôle ni calculs" >&2; fi
echo "Configuration globale installée dans $DST ($(find "$DST/agents" -name '*.md' | wc -l) agents)"
