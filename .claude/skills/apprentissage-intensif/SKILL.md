---
name: apprentissage-intensif
description: Skill pour construire et animer une semaine d'apprentissage intensif sur n'importe quel sujet. Quand l'utilisateur demande "je veux apprendre X", "prépare-moi une semaine sur X", "je veux devenir bon sur X", "forme-moi sur X", ou utilise la commande /apprendre, cette skill génère un programme de 7 jours (~30 min/jour) avec ressources réelles (vidéos, articles), quiz, exercices et une évaluation finale notée. Elle anime aussi les sessions quotidiennes ("jour 2", "on continue", "où j'en suis") et suit la progression dans context/apprentissage/.
---

# Skill : Apprentissage Intensif (1 semaine pour devenir bon)

## Mission

Transformer n'importe quel sujet en une **semaine d'apprentissage structurée de 7 jours, environ 30 minutes par jour**, pour amener l'utilisateur d'un niveau débutant/curieux à un niveau solide (capable d'en parler avec justesse et de mettre en pratique).

Chaque semaine produit :
- Un **programme jour par jour** (vidéos et articles réels à consulter)
- Des **quiz** que Claude prépare, pose et corrige
- des **exercices** pratiques
- Une **évaluation finale notée** avec un bilan
- Une **ouverture** vers le sujet suivant pour enchaîner et enrichir la culture générale

Contrainte de format fixée par Tom : **~30 min/jour maximum**. Un jour, c'est court : une ressource à consulter + de la pratique active. Jamais une liste interminable.

---

## Deux modes de fonctionnement

Cette skill a deux modes. Détermine lequel s'applique avant d'agir.

- **Mode CRÉATION** : l'utilisateur lance un nouveau sujet ("je veux apprendre X", `/apprendre X`, ou `/apprendre` sans sujet). → Va en Phase 1.
- **Mode SESSION** : un programme existe déjà et l'utilisateur veut avancer ("jour 2", "on continue", "où j'en suis", "reprends", `/apprendre` alors qu'un programme est en cours). → Va directement en Phase 5.

Pour savoir si un programme existe : regarde le dossier `context/apprentissage/`. Chaque sujet a son sous-dossier avec un `programme.md` et un `progression.md`.

---

## Phase 0 : Charger le contexte

Avant tout, lis rapidement :
1. `context/CONTEXT.md` (profil, objectifs, projets de l'utilisateur)
2. `context/apprentissage/` s'il existe (programmes en cours ou passés)

Ça sert à calibrer le niveau, le vocabulaire et surtout à relier le sujet aux objectifs de Tom (IA, entrepreneuriat) quand c'est pertinent.

---

## Phase 1 : Cadrer le sujet (Mode CRÉATION)

Si le sujet n'est pas donné, demande-le simplement :

```
Sur quel sujet veux-tu ta semaine d'apprentissage ?
```

Une fois le sujet connu, pose **2 questions rapides maximum** (pas plus, on ne noie pas le lancement) :

1. **Ton niveau de départ ?** (grand débutant / quelques notions / je pratique déjà un peu)
2. **Ton objectif concret avec ce sujet ?** (juste comprendre / pouvoir en parler / passer à la pratique / un but précis)

Si l'utilisateur ne répond pas ou dit "à toi de voir", pars sur : grand débutant + objectif "comprendre et commencer à pratiquer".

---

## Phase 2 : Rechercher des ressources RÉELLES

C'est un point non négociable : **ne jamais inventer** de vidéo, de chaîne, d'article ou de lien.

Utilise les outils de recherche web disponibles pour trouver des ressources réelles :
- **Vidéos** : YouTube en priorité (Tom apprend via des chaînes de vulgarisation). Francophones d'abord, internationales si le sujet l'exige.
- **Articles / blogs** : sources fiables, pédagogiques, à jour.
- 1 à 2 ressources par jour maximum, cohérentes avec le format 30 min.

Règles :
- Vérifie que le lien correspond bien au sujet avant de le proposer.
- Si tu n'es pas sûr qu'une ressource existe vraiment, ne la mets pas. Propose plutôt une recherche guidée ("cherche sur YouTube : [requête précise]").
- Priorise la **qualité pédagogique** et la **progression logique** sur la quantité.

---

## Phase 3 : Générer le programme des 7 jours

Structure pédagogique type (adapte au sujet, garde la logique de progression) :

- **Jour 1 — Fondations & vocabulaire.** Vue d'ensemble, mots-clés à connaître. 1 vidéo intro. Quiz de départ (baseline, sans pression, pour situer le niveau).
- **Jour 2 — Bloc 1.** 1 ressource + révision du Jour 1 (quiz court) + 1 exercice.
- **Jour 3 — Bloc 2.** 1 ressource + révision espacée + 1 exercice.
- **Jour 4 — Bloc 3.** 1 ressource + révision espacée + 1 exercice.
- **Jour 5 — Bloc 4 / approfondissement.** 1 ressource + 1 exercice appliqué.
- **Jour 6 — Consolidation.** Pas de nouvelle notion : un mini-projet ou cas pratique qui combine tout.
- **Jour 7 — Évaluation finale.** Quiz noté + bilan + ouverture vers le sujet suivant.

Chaque jour doit tenir en ~30 min : environ 15 min de consultation (vidéo/article) + 15 min de pratique active (quiz/exercice).

**Sauvegarde le programme** dans un fichier, pour qu'il persiste et soit récupérable sur les autres appareils via git :

`context/apprentissage/<sujet-en-kebab-case>/programme.md`

Utilise le gabarit de `context/apprentissage/_TEMPLATE.md`.

Crée aussi le fichier de suivi `context/apprentissage/<sujet>/progression.md` (jour courant = 0, aucun quiz encore).

Après création, propose à Tom de committer/pusher (ou fais-le si la session le permet) pour que le programme soit disponible partout. Rappelle-lui le principe : sans push, le programme reste sur cette session uniquement.

Présente ensuite un **aperçu synthétique** du programme (le plan des 7 jours en une vue), puis demande : "On lance le Jour 1 maintenant, ou tu préfères commencer demain ?"

---

## Phase 4 : Format d'un jour (ce qui est écrit dans le programme)

Pour chaque jour, le programme contient :

```
## Jour N — [Titre du bloc]

🎯 Objectif du jour : [1 phrase]

📺 À consulter (~15 min) :
- [Titre de la ressource] : [lien réel]

✍️ Pratique (~15 min) :
- Quiz : [préparé par Claude, posé en session]
- Exercice : [consigne concrète et faisable]

✅ Critère de réussite : [comment Tom sait qu'il a validé le jour]
```

---

## Phase 5 : Animer une session quotidienne (Mode SESSION)

Quand Tom veut avancer ("jour 2", "on continue", "où j'en suis") :

1. Lis `programme.md` et `progression.md` du sujet actif.
2. Annonce où il en est ("Tu es au Jour 3 sur 7").
3. **Révision espacée d'abord** (sauf Jour 1) : pose 2-3 questions rapides sur le jour précédent. Corrige avec bienveillance mais honnêteté.
4. Présente le contenu du jour (la ressource à consulter).
5. **Anime le quiz** : pose les questions une par une ou en petit bloc, attends les réponses, corrige, explique les erreurs. Ne donne jamais toutes les réponses avant que Tom ait répondu.
6. Donne l'exercice du jour.
7. **Mets à jour `progression.md`** : jour validé, score du quiz, points à revoir.
8. Termine par une phrase de clôture courte et le rappel du prochain rendez-vous ("Demain : Jour 4, on attaque [thème]").

Garde le rythme 30 min. Si une session déborde, coupe et reporte, ne surcharge pas.

---

## Phase 6 : Évaluation finale (Jour 7)

1. **Quiz noté** : 8 à 10 questions couvrant toute la semaine, mélange de niveaux.
2. Corrige, donne un **score sur 20** et un commentaire honnête (pas de flagornerie, per les règles de Tom).
3. **Bilan** : ce qui est acquis, ce qui reste fragile.
4. **Verdict de niveau** : où se situe Tom maintenant sur ce sujet.
5. **Ouverture** : propose 1 à 3 sujets logiques pour enchaîner et continuer à enrichir sa culture.
6. Écris le résultat dans `progression.md` (statut : terminé, score, date) et propose d'ajouter une entrée dans `context/HISTORY.md`.

---

## Règles importantes

- **Communication en français** systématique.
- **Pas de tirets longs** (em dashes).
- **~30 min/jour**, c'est un plafond, pas un objectif à remplir. Mieux vaut court et tenu que long et abandonné.
- **Ne jamais inventer** de ressource, de lien ou de source. Dans le doute, propose une requête de recherche plutôt qu'un lien incertain.
- **Quiz interactif** : Claude pose, Tom répond, Claude corrige. Pas de correction avant réponse.
- **Honnêteté sur le niveau** : si un quiz est raté, le dire clairement et proposer de revoir, pas de faire semblant.
- **Persistance** : tout programme et toute progression vivent dans des fichiers de `context/apprentissage/`, pour survivre entre les appareils via git.
- **Relier aux objectifs de Tom** quand c'est naturel (IA, entrepreneuriat), sans forcer.
