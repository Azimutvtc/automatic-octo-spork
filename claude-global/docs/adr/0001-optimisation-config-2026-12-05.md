# ADR 0001 — Optimisation de la configuration globale (5 décembre 2026)

## Contexte
Audit de la configuration du 5 déc. 2026 (session cloud Claude Code). Constats vérifiés :
- configuration réinstallée à chaque conteneur depuis la tête de `main` de ce dépôt **public**, en root, échecs masqués ;
- registre `~/.claude/PROJETS.md` absent et impossible à conserver (conteneur éphémère, dépôt public) ;
- hook `secret-guard` en PostToolUse : n'empêche pas l'écriture, ignore les `.md`, rate les mots de passe génériques et les écritures par Bash (2 échecs sur 4 essais) ;
- 4 paires d'agents redondantes ; dev-ios et dev-android séparés alors que les applis Azimut sont en Expo (multiplateforme) ;
- modèle Fable utilisé par les tâches programmées mais absent de la directive (non modifié : la directive v2 de l'utilisateur est conservée telle quelle).

## Décisions
1. **Registre** : `PROJETS.md` abandonné (conteneur éphémère, dépôt public) ; la supervision suit la directive v2 (§ 13 : `docs/pilotage/` pour Azimut). Studio Control est hors périmètre (décision de l'utilisateur du 5 déc. 2026).
2. **Hook** : `secret-guard` v2 en **PreToolUse** sur Write, Edit, MultiEdit et Bash ; bloque (code 2) ; couvre les `.md` ;
   détecte aussi identifiants dans une URL et mots de passe littéraux ; marqueur `secret-guard:ignore` pour les faux positifs.
   Tests : `tests/secret-guard.test.sh` (15 cas), lancés par `install.sh`. Mesure : 0 faux positif sur les 2 103 fichiers du dépôt `azimut`.
3. **Agents** (32 → 27, en comptant les 4 agents ajoutés par la directive v2 : concurrence-innovation, devops, documentation, financier) :
   - `architecte-logiciel` → fusionné dans `directeur-technique` ;
   - `expert-qualite` → fusionné dans `auditeur-independant` ;
   - `expert-api` → fusionné dans `dev-backend` ;
   - `expert-marketing` + `expert-monetisation` → `expert-strategie-commerciale` ;
   - `dev-ios` + `dev-android` → `dev-mobile` ;
   - `expert-maintenance` : haiku → sonnet (il modifie des dépendances).
4. **Installation** : le script de l'environnement cloud récupère un **commit figé** (SHA) et vérifie qu'il l'a bien obtenu ;
   en cas d'échec, il écrit une directive de secours qui oblige Claude à prévenir l'utilisateur (voir `bootstrap-environnement.sh`).
   `install.sh` retire les agents fusionnés et s'arrête si la fusion de `settings.json` ou les tests du hook échouent.

## Conséquences
- Toute évolution de ce dépôt n'atteint les sessions qu'après mise à jour volontaire du SHA dans l'environnement cloud.
- Les commandes `/audit`, `/inventaire`, `/nouveau-projet` écrivent dans la supervision définie par la directive.

## Retour arrière
- Environnement cloud : remettre l'ancien script (conservé ci-dessous) avec `update_environment` ou dans les réglages.
  ```
  d=$(mktemp -d)
  if git clone --depth 1 -q https://github.com/Azimutvtc/automatic-octo-spork "$d/c" && [ -f "$d/c/claude-global/install.sh" ]; then
    bash "$d/c/claude-global/install.sh" || echo "Installation de la config Claude échouée"
  fi
  rm -rf "$d"
  true
  ```
- Dépôt : `git revert` du commit de cette ADR, ou figer le SHA `6d758dabf13133dcad74ee2c5fe0167f7d9c7f23` (état antérieur).
