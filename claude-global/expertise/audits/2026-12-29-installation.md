# Rapport d'installation, 29 décembre 2026

## Installé
| Élément | Nombre | Preuve |
|---|---:|---|
| Spécialistes (`agents/cabinet/`) | 37 | `verifier.py` : noms, parties, outils et renvois contrôlés |
| Commandes du cabinet | 18 | `verifier.py` ; `/audit` existait déjà et garde sa partie logicielle |
| Compétence `expertise` | 1 | vue dans la liste de la session du 29/12/2026 |
| Règles vérifiées (`connaissances/`) | 20 | champs, date et lien contrôlés, sources rouvertes |
| Modèles, calculs, méthode, sources, veille | — | 9 essais de calcul réussis |

`comptabilite`, `international`, `patrimoine` et `sectoriel` n'ont pas encore de fiche : elles s'ajoutent quand une vraie question en demande une.

## Fichiers modifiés dans ce qui existait
`CLAUDE.md` (§ 14 et § 17), `commands/audit.md`, `install.sh`, `README.md`, `.gitignore`, le contrôle automatique du dépôt. Copie de l'existant faite avant chaque installation dans `~/.claude/backups/`.

## Connecteurs et accès
- Utilisés : recherche web et lecture de pages, déjà présents. Aucun connecteur ajouté.
- Six sites officiels ouverts dans l'environnement, avec l'accord du propriétaire.
- Absents : Légifrance (refuse les robots), Judilibre par interface, comptes bancaires, espace des impôts, Urssaf. Non demandés.

## Essais
Dix dossiers fictifs : voir `../tests/RESULTATS.md`.

## Vérifié, pas vérifié
- **Vérifié** : installation dans un dossier vide et par-dessus l'existant, contrôles, calculs, réponses aux dix dossiers.
- **Pas vérifié** : appel d'un spécialiste par son nom dans une nouvelle session ; installation automatique dans l'environnement cloud (elle attend la fusion puis le changement de version) ; installation sur un ordinateur Windows ou Mac.

## Limites
- Ni titre, ni certification, ni assurance, ni secret professionnel.
- Une règle datée vieillit : elle se revérifie avant usage.
- Aucune surveillance automatique.

## Autorisations toujours nécessaires
Envoyer, déposer, transmettre, signer, accepter, payer, souscrire, supprimer sans retour, changer une protection ou une donnée réelle : voir la partie 10 de `METHODE.md`.

## Coût
0 €. Les spécialistes consomment l'abonnement Claude existant : les niveaux 3 et 4 en consomment nettement plus que les niveaux 1 et 2.

## Améliorations possibles
Calcul de l'impôt sur le revenu et des cotisations avec barème daté ; fiches sur la comptabilité et les secteurs ; `/veille` programmée une fois par mois, avec accord.

## Revenir en arrière
Voir `docs/adr/0002-cabinet-expertise-2026-12-29.md`.
