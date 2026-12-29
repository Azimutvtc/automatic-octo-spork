# Cabinet d'expertise

Une méthode, des spécialistes et des outils de vérification, chargés seulement quand une question le demande.

- `METHODE.md` : la règle commune à tous. `SOURCES.md` : où chercher. `CATALOGUE.md` : qui fait quoi (fabriqué).
- `connaissances/` : règles générales vérifiées, datées, avec leur source. Jamais un cas réel.
- `modeles/` : dossier, connaissance, note, dossier pour un professionnel.
- `simulations/` : calculs reproductibles et leurs essais.
- `tests/` : dix dossiers fictifs et ce qu'ils doivent prouver.
- `veille/` : ce qui a changé, à chaque lancement de `/veille`. Rien ne surveille en arrière-plan.
- `audits/` : rapports d'installation et de contrôle du cabinet lui-même.

**Les dossiers réels ne sont pas ici** : ce dépôt est public. Voir la partie 9 de `METHODE.md`.

Contrôle : `python3 claude-global/expertise/verifier.py`. Refaire le catalogue : `python3 claude-global/expertise/verifier.py --ecrire`.

## Ce qui a été adapté du plan demandé
`agents/` et `skills/` restent là où Claude Code les lit (`~/.claude/agents`, `~/.claude/skills`). `config/`, `sources/` et `jurisprudence/` tiennent dans `METHODE.md`, `SOURCES.md` et `connaissances/`. `dossiers/` et `archives/` sont hors du dépôt, pour la confidentialité.
