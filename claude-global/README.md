# Configuration globale Claude Code

Source versionnée de `~/.claude` : directive globale (`CLAUDE.md`), 27 agents techniques, 37 spécialistes du cabinet
d'expertise (`agents/cabinet/`, `expertise/`, compétence `expertise`), commandes et hook `secret-guard`. Le registre des projets reste privé (hors de ce dépôt public).

Installation (idempotente, sauvegarde l'existant) : `./claude-global/install.sh`

Tests du hook : `bash claude-global/tests/secret-guard.test.sh`. Contrôle du cabinet : `python3 claude-global/expertise/verifier.py`.
Cabinet : `expertise/README.md`, résultats des essais dans `expertise/tests/RESULTATS.md`, rapport dans `expertise/audits/`.

Environnement cloud : le script stocké dans l'environnement « Default » installe un **commit figé** de ce dépôt
(modèle : `bootstrap-environnement.sh`). Après une modification ici, mettre à jour le SHA dans l'environnement,
sinon les sessions gardent l'ancienne version. Décisions : `docs/adr/`.
Supervision : voir la directive (§ 13) ; pas de fichier local.
