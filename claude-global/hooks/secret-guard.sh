#!/usr/bin/env bash
# PostToolUse (Write|Edit|MultiEdit) : signale à Claude un secret probable dans le fichier modifié.
f=$(jq -r '.tool_input.file_path // empty' 2>/dev/null)
[ -n "$f" ] && [ -f "$f" ] || exit 0
case "$f" in *.md|*.lock|*-lock.json) exit 0;; esac
re='(AKIA[0-9A-Z]{16}|sk_live_[0-9a-zA-Z]{20,}|sk-[A-Za-z0-9_-]{32,}|ghp_[0-9A-Za-z]{36}|github_pat_[0-9A-Za-z_]{50,}|xox[baprs]-[0-9A-Za-z-]{10,}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJhbGciOi[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})'
if grep -nE "$re" "$f" >/dev/null 2>&1; then
  echo "secret-guard : secret probable dans $f (lignes $(grep -nE "$re" "$f" | cut -d: -f1 | paste -sd, -)). Retire-le, utilise une variable d'environnement ou un gestionnaire de secrets, et vérifie .gitignore." >&2
  exit 2
fi
exit 0
