---
description: "Ouvrir ou mettre à jour un dossier confidentiel"
argument-hint: "[titre, ou ce qui a changé]"
disable-model-invocation: true
---
Lis `~/.claude/expertise/METHODE.md`, puis traite : $ARGUMENTS

Agent `gestionnaire-dossiers`, modèle `~/.claude/expertise/modeles/dossier.md`. Un dossier n'entre jamais dans un dépôt Git. Demande une seule fois où le garder s'il n'a pas de place connue : document Claude privé (conseillé, il survit à la session) ou fichier local. Termine par la synthèse, la prochaine échéance et la prochaine action.
