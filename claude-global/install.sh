#!/usr/bin/env bash
# Installe la configuration globale dans ~/.claude sans écraser l'existant (sauvegarde horodatée).
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"; DST="$HOME/.claude"; TS=$(date +%Y%m%d-%H%M%S)
mkdir -p "$DST"/{agents,commands,hooks}
if [ -f "$DST/CLAUDE.md" ] && ! cmp -s "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; then
  cp "$DST/CLAUDE.md" "$DST/CLAUDE.md.bak-$TS"
  if ! grep -q "Directive globale permanente" "$DST/CLAUDE.md"; then
    { cat "$DST/CLAUDE.md"; echo; cat "$SRC/CLAUDE.md"; } > "$DST/CLAUDE.md.new" && mv "$DST/CLAUDE.md.new" "$DST/CLAUDE.md"
  else cp "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; fi
else cp "$SRC/CLAUDE.md" "$DST/CLAUDE.md"; fi
cp "$SRC"/agents/*.md "$DST/agents/"; cp "$SRC"/commands/*.md "$DST/commands/"; cp "$SRC"/hooks/*.sh "$DST/hooks/"
chmod +x "$DST"/hooks/*.sh
[ -f "$SRC/PROJETS.md" ] && [ ! -f "$DST/PROJETS.md" ] && cp "$SRC/PROJETS.md" "$DST/PROJETS.md" || true
if [ -f "$DST/settings.json" ]; then
  cp "$DST/settings.json" "$DST/settings.json.bak-$TS"
  jq -s '.[0] as $a | .[1].hooks.PostToolUse as $n | $a * {hooks: (($a.hooks // {}) | .PostToolUse = (((.PostToolUse // []) | map(select(tostring | contains("secret-guard") | not))) + $n))}' \
    "$DST/settings.json" "$SRC/settings.hooks.json" > "$DST/settings.json.new" 2>/dev/null \
    && mv "$DST/settings.json.new" "$DST/settings.json" || echo "settings.json non fusionné : à vérifier manuellement"
else cp "$SRC/settings.hooks.json" "$DST/settings.json"; fi
echo "Configuration globale installée dans $DST"
