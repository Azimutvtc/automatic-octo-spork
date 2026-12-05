# Configuration globale Claude Code

Source versionnée de `~/.claude` : directive globale (`CLAUDE.md`), 23 agents spécialisés, commandes
(`/audit`, `/inventaire`, `/nouveau-projet`, `/livrer`) et hook `secret-guard`. Le registre des projets reste privé (hors de ce dépôt public).

Installation (idempotente, sauvegarde l'existant) : `./claude-global/install.sh`

Tests du hook : `bash claude-global/tests/secret-guard.test.sh`.

Environnement cloud : le script stocké dans l'environnement « Default » installe un **commit figé** de ce dépôt
(modèle : `bootstrap-environnement.sh`). Après une modification ici, mettre à jour le SHA dans l'environnement,
sinon les sessions gardent l'ancienne version. Décisions : `docs/adr/`.
Registre des projets : Studio Control (artifact claude.ai), pas de fichier local.
