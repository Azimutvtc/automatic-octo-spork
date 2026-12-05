---
description: Audit complet d'un projet (architecture, sécurité, tests, dette, conformité, coûts)
argument-hint: [chemin ou nom du projet]
---
Réalise l'audit du projet $ARGUMENTS (répertoire courant par défaut) selon la section « Inventaire et audit » de la directive globale.

1. Inventaire : stack, structure, dépendances, services externes, CI, déploiement, documentation, tests.
2. Lance réellement les contrôles disponibles (tests, linter, `npm audit`/`pip-audit`, gitleaks, semgrep, trivy s'ils sont installés). Indique ceux qui ne le sont pas.
3. Mobilise en parallèle uniquement les agents utiles : `expert-cybersecurite`, `architecte-logiciel`, `expert-tests`, et `expert-rgpd` si des données personnelles sont traitées.
4. Rapport : forces, anomalies classées par gravité avec preuve, dette technique, avancement estimé sur critères objectifs, actions prioritaires, décisions attendues.
5. Mets à jour la fiche du projet dans `~/.claude/PROJETS.md` (ou le registre de supervision du projet).
Ne modifie aucun code pendant l'audit.
