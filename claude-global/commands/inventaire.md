---
description: Recenser tous les projets accessibles et mettre à jour le registre
---
1. Liste les dépôts réellement accessibles (outil `list_repos` ; `gh` seulement si `gh auth status` réussit), les artifacts (`list_artifacts`) et les dossiers locaux.
2. Pour chacun : nom, description, stack, dernière activité, branches et PR ouvertes, CI, état (actif / en pause / vide).
3. Mets à jour le registre Studio Control (artifact `f5b1bfd9-107c-40c3-ac90-3025b5a42f74`, collection `projects`) : `db_list`, puis `db_write` en `merge` avec `ifVersion` ; n'efface jamais un champ saisi par l'utilisateur.
4. Signale les projets connus (AZIMUT VTC, Client, Chauffeur, Manager, Gestion…) introuvables, avec l'accès qui manque.
