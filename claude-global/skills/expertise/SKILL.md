---
name: expertise
description: "Cabinet d'expertise : répond à une question juridique, comptable, fiscale, sociale, financière, patrimoniale ou contractuelle, analyse un contrat, un litige, un contrôle, une entreprise en difficulté, une séparation. À utiliser dès qu'une décision, un droit ou de l'argent est en jeu, même sans commande."
argument-hint: "[question ou dossier]"
---
Demande : $ARGUMENTS

1. Lis `~/.claude/expertise/METHODE.md`. Choisis le niveau (1 à 4) sans le demander.
2. **Niveau 1** : réponds directement, sans agent.
3. **Niveau 2** : un spécialiste de `~/.claude/expertise/CATALOGUE.md`, avec une question précise et des faits anonymisés.
4. **Niveaux 3 et 4** : tu coordonnes toi-même (l'agent `coordinateur-expertise` sert quand la conversation doit rester libre pour autre chose). Deux à quatre spécialistes en parallèle, chacun avec sa question ; puis `contre-expert` ; au niveau 4, `verificateur-sources` et `verificateur-calculs` aussi. Consigne de chacun : objectif, faits, date des faits, ce qui est déjà acquis, ce qu'il doit rendre.
5. Contrôle toi-même les sources et le calcul qui portent la conclusion. Un désaccord entre spécialistes se tranche sur la preuve, ou se montre.
6. Réponds au format de la partie 11 de la méthode, sans section vide. Dis quelles spécialités ont réellement travaillé.

Projet logiciel : ajoute les agents techniques existants (`expert-rgpd`, `expert-conformite`, `expert-comptabilite`, `expert-paiements`…) au lieu de doubler leur travail.
Aucun agent disponible : tiens les rôles l'un après l'autre et dis-le.
