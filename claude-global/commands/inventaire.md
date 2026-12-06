---
description: Recenser tous les projets accessibles et mettre à jour le registre
---
1. Liste les dépôts réellement accessibles (outil `list_repos` ; `gh` seulement si `gh auth status` réussit), les artifacts (`list_artifacts`) et les dossiers locaux.
2. Pour chacun : nom, description, stack, dernière activité, branches et PR ouvertes, CI, état (actif / en pause / vide).
3. Mets à jour la fiche de chaque projet dans la supervision du projet définie par la directive (Azimut : `docs/pilotage/` du dépôt `azimut`), sans effacer les informations saisies par l'utilisateur ; propose une fiche pour un projet qui n'en a pas.
4. Ignore les projets que la directive déclare « plus à gérer ». Signale les projets connus (AZIMUT VTC, Client, Chauffeur, Manager, Gestion…) introuvables, avec l'accès qui manque.
