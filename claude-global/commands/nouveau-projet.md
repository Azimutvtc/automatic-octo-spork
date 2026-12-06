---
description: Initialiser un nouveau projet selon la directive globale
argument-hint: [nom] [description]
---
Initialise le projet $ARGUMENTS :
1. Clarifie objectif, utilisateurs, contraintes réglementaires, budget (pose les questions manquantes).
2. Propose la stack (agent `directeur-technique`) avec justification coût/qualité ; attends la validation.
3. Crée : README, CLAUDE.md de projet (spécificités seulement), `.gitignore` incluant les secrets, structure de tests, CI (tests + gitleaks + dépendances), `docs/adr/0001-stack.md`.
4. Crée la fiche du projet dans sa supervision (pour un dépôt : `docs/pilotage/`), proposée à l'utilisateur avant création.
