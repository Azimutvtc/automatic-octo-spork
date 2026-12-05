#!/usr/bin/env bash
# secret-guard v2 — hook PreToolUse (Write | Edit | MultiEdit | Bash).
# Bloque AVANT l'écriture (code 2) tout contenu ou commande qui contient un secret probable.
# Faux positif : ajouter « secret-guard:ignore » sur la ligne concernée (ex. valeur factice documentée).
# Sans jq, le hook laisse passer (pour ne pas bloquer tout le travail) et le signale dans ses tests.
command -v jq >/dev/null 2>&1 || exit 0
input=$(cat)
tool=$(printf '%s' "$input" | jq -r '.tool_name // empty' 2>/dev/null)
file=$(printf '%s' "$input" | jq -r '.tool_input.file_path // empty' 2>/dev/null)
case "$file" in *.lock|*-lock.json|*/package-lock.json) exit 0;; esac
text=$(printf '%s' "$input" | jq -r '[.tool_input.content?, .tool_input.new_string?, (.tool_input.edits[]?.new_string), .tool_input.command?] | map(select(. != null)) | join("\n")' 2>/dev/null)
[ -n "$text" ] || exit 0
text=$(printf '%s\n' "$text" | grep -v 'secret-guard:ignore')

# 1. Formats de clés connus (forte confiance).
strong='(AKIA[0-9A-Z]{16}|sk_live_[0-9a-zA-Z]{20,}|rk_live_[0-9a-zA-Z]{20,}|whsec_[0-9a-zA-Z]{24,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9_-]{32,}|gh[pousr]_[0-9A-Za-z]{36}|github_pat_[0-9A-Za-z_]{50,}|glpat-[0-9A-Za-z_-]{20,}|xox[baprs]-[0-9A-Za-z-]{10,}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJhbGciOi[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,})'
# 2. Mots de passe génériques : identifiants dans une URL, affectations littérales.
generic='([a-zA-Z][a-zA-Z0-9+.-]*://[^/[:space:]:@"'"'"']+:[^/[:space:]@"'"'"']{6,}@|(password|passwd|pwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|mot_?de_?passe)["'"'"']?[[:space:]]*[:=][[:space:]]*["'"'"'][^"'"'"'[:space:]]{10,}["'"'"'])'
# Valeurs factices ou variables : non bloquées.
placeholder='(\$\{?[A-Za-z_]|<[^>]*>|\{\{|\*\*\*|x{4,}|X{4,}|changeme|change_me|:(password|passwd|pass|motdepasse|mot_de_passe|secret)@|votre|your[_-]|placeholder|dummy|factice|process\.env|Deno\.env|os\.environ|getenv|import\.meta\.env|secrets\.)'

hits=$(printf '%s\n' "$text" | grep -nE "$strong")
ghits=$(printf '%s\n' "$text" | grep -niE "$generic" | grep -viE "$placeholder")
if [ -n "$hits$ghits" ]; then
  lines=$(printf '%s\n%s\n' "$hits" "$ghits" | cut -d: -f1 | grep -E '^[0-9]+$' | sort -nu | paste -sd, -)
  echo "secret-guard : action bloquée (${tool:-outil}${file:+ sur $file}) : secret probable aux lignes $lines du contenu. Utilise une variable d'environnement ou un gestionnaire de secrets (jamais dans le code, un .md ou un commit). Si c'est une valeur factice, ajoute « secret-guard:ignore » sur la ligne." >&2
  exit 2
fi
exit 0
