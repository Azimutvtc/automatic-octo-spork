#!/usr/bin/env bash
# Tests du hook secret-guard. Les faux secrets sont assemblés à l'exécution pour que ce fichier n'en contienne aucun.
# Usage : bash claude-global/tests/secret-guard.test.sh
HOOK="$(cd "$(dirname "$0")/.." && pwd)/hooks/secret-guard.sh"
fail=0; n=0
run() { # $1 attendu (0|2)  $2 description  $3 JSON
  n=$((n+1)); printf '%s' "$3" | bash "$HOOK" >/dev/null 2>&1; got=$?
  if [ "$got" = "$1" ]; then echo "ok   $2"; else echo "ECHEC $2 (attendu $1, obtenu $got)"; fail=$((fail+1)); fi
}
j() { jq -cn --arg t "$1" --arg f "$2" --arg c "$3" '{tool_name:$t, tool_input:({file_path:$f} + (if $t=="Bash" then {command:$c} elif $t=="Edit" then {new_string:$c} else {content:$c} end))}'; }
aws="AKIA""ABCDEFGHIJKLMNOP"
ant="sk-ant-api03-""$(printf 'a%.0s' {1..40})"
pk="-----BEGIN RSA ""PRIVATE KEY-----"
pg="postgres://admin:""Sup3rS3cret!@db.example.com/app"
pw="password = '""Tr0ub4dor&3xyz'"
jwt="eyJhbGciOi""JIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U"

run 2 "clé AWS dans un .ts (Write)"                     "$(j Write /p/a.ts "const k = '$aws'")"
run 2 "clé Anthropic dans un .md (Write)"               "$(j Write /p/README.md "cle : $ant")"
run 2 "clé privée (Edit)"                               "$(j Edit /p/k.pem "$pk")"
run 2 "URL PostgreSQL avec mot de passe (.env)"         "$(j Write /p/.env "DATABASE_URL=$pg")"
run 2 "mot de passe littéral (Write)"                   "$(j Write /p/c.py "$pw")"
run 2 "JWT (service_role) dans un .ts"                  "$(j Write /p/s.ts "const k='$jwt'")"
run 2 "secret dans une commande Bash"                   "$(j Bash '' "echo $aws > cle.txt")"
run 2 "MultiEdit"                                       "$(jq -cn --arg c "$aws" '{tool_name:"MultiEdit",tool_input:{file_path:"/p/a.ts",edits:[{new_string:"x"},{new_string:$c}]}}')"
run 0 "code ordinaire"                                  "$(j Write /p/a.ts "export const total = prix * 1.2;")"
run 0 "variable d'environnement"                        "$(j Write /p/a.ts "const pwd = process.env.DB_PASSWORD;")"
run 0 "valeur factice documentée"                       "$(j Write /p/.env.example "DATABASE_URL=postgres://user:<mot_de_passe>@hote/base")"
run 0 "URL sans identifiants"                           "$(j Write /p/a.ts "fetch('https://api.example.com/v1')")"
run 0 "marqueur secret-guard:ignore"                    "$(j Write /p/t.ts "const k = '$aws' // secret-guard:ignore")"
run 0 "commande Bash ordinaire"                         "$(j Bash '' "npm test --workspaces")"
run 0 "fichier de verrouillage"                         "$(j Write /p/package-lock.json "$jwt")"
echo "---"; echo "$((n-fail))/$n réussis"; [ "$fail" = 0 ]
