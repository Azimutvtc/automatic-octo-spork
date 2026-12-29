# ADR 0002 — Cabinet d'expertise (29 décembre 2026)

## Contexte
Le propriétaire a demandé un cabinet complet (droit, comptabilité, fiscalité, social, finance, patrimoine), utilisable depuis n'importe quel projet, sans titre professionnel inventé, sans source inventée et sans dépense.

## Décisions
1. **Une compétence, `expertise`**, chargée seulement quand une question touche un droit, de l'argent ou un contrat. Elle choisit le niveau (1 à 4). Une question simple reçoit une réponse simple, sans agent.
2. **37 spécialistes** dans `agents/cabinet/`, séparés des agents techniques. Chacun renvoie à une méthode unique (`expertise/METHODE.md`) au lieu de la recopier.
3. **Aucun service extérieur installé.** Recherche et lecture par les outils déjà présents.
4. **Dossiers réels hors du dépôt**, qui est public. `dossiers/` et `archives/` sont ignorés par Git et refusés par `verifier.py`.
5. **Calculs dans un outil essayé** (`simulations/calculs.py`), pour les cas qui reviennent ; le reste se pose à la main, avec sa source.
6. **Contre-expertise par un autre agent** au niveau 4 : un rédacteur qui change de rôle ne se contrôle pas.
7. **Aucune surveillance en arrière-plan.** `/veille` se lance à la demande ; une tâche programmée se crée avec l'accord du propriétaire.

## Installation et retour arrière
`install.sh` copie d'abord ce qu'il peut toucher dans `~/.claude/backups/cabinet-<date>/`, et garde les cinq dernières copies.
- Tout remettre comme avant : recopier le contenu de cette copie dans `~/.claude`.
- Retirer seulement le cabinet : supprimer `~/.claude/agents/cabinet`, `~/.claude/expertise`, `~/.claude/skills/expertise`, les commandes du cabinet, et le § 17 de `~/.claude/CLAUDE.md`. `/audit` existait déjà : la reprendre dans la copie.
- Environnement cloud : remettre le numéro de version précédent, `e664553c68f1fbaf2624f12c930a949da3cea04a`.

## Conséquences
- Les spécialistes sont appelables par leur nom dans une **nouvelle** session, pas dans celle qui les installe.
- Une nouvelle version n'atteint les sessions cloud qu'après changement du numéro de version dans l'environnement.
