---
description: Audit complet d'un projet (architecture, sécurité, tests, dette, conformité, coûts) ou d'un dossier juridique, comptable ou financier
argument-hint: [chemin, nom du projet ou dossier]
---
**Si la demande porte sur un dossier** (contrat, comptes, litige, société, patrimoine) et non sur un logiciel : applique `~/.claude/expertise/METHODE.md` au niveau 4, lis toutes les pièces, contrôle les comptes avec `auditeur-comptable` et la conformité avec `auditeur-conformite` si besoin, puis `contre-expert`. Rends anomalies, preuves, gravité et corrections. Sinon :

Réalise l'audit du projet $ARGUMENTS (répertoire courant par défaut) selon la section « Inventaire et audit » de la directive globale.

1. Inventaire : stack, structure, dépendances, services externes, CI, déploiement, documentation, tests.
2. Lance réellement les contrôles disponibles (tests, linter, `npm audit`/`pip-audit`, gitleaks, semgrep, trivy s'ils sont installés). Indique ceux qui ne le sont pas.
3. Mobilise en parallèle uniquement les agents utiles : `expert-cybersecurite`, `directeur-technique`, `expert-tests`, et `expert-rgpd` si des données personnelles sont traitées.
4. Rapport : forces, anomalies classées par gravité avec preuve, dette technique, avancement estimé sur critères objectifs, actions prioritaires, décisions attendues.
5. Mets à jour la fiche et l'état de reprise dans la supervision du projet définie par la directive (Azimut : `docs/pilotage/` du dépôt `azimut`). Valeur inconnue : « non évalué ».
Ne modifie aucun code pendant l'audit.
