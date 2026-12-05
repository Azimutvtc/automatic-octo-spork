# Script de configuration de l'environnement cloud « Default » (copie de référence ; la version active est
# stockée dans l'environnement). Remplacer SHA par le commit validé à chaque mise à jour de ce dépôt.
SHA=__SHA__
d=$(mktemp -d); ok=
if git -C "$d" init -q && git -C "$d" fetch -q --depth 1 https://github.com/Azimutvtc/automatic-octo-spork "$SHA" \
   && git -C "$d" checkout -q FETCH_HEAD && [ "$(git -C "$d" rev-parse HEAD)" = "$SHA" ] \
   && bash "$d/claude-global/install.sh"; then ok=1; fi
rm -rf "$d"
if [ -z "$ok" ]; then
  mkdir -p "$HOME/.claude"
  printf '%s\n' "# ALERTE : configuration globale NON installée" "" "Le script de l'environnement n'a pas pu installer la directive globale (commit $SHA)." "Dis-le à l'utilisateur dans ta première réponse, avant toute autre chose." >> "$HOME/.claude/CLAUDE.md"
fi
true
