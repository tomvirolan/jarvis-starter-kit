# Dossier Apprentissage

Ce dossier contient mes semaines d'apprentissage intensif, gérées par la skill `apprentissage-intensif` et la commande `/apprendre`.

## Organisation

- `_TEMPLATE.md` : gabarit d'un programme de semaine (ne pas supprimer).
- `<sujet>/programme.md` : le programme des 7 jours d'un sujet.
- `<sujet>/progression.md` : mon avancement (jour courant, scores de quiz, points à revoir).

Un sous-dossier est créé automatiquement pour chaque nouveau sujet.

## Comment lancer

- `/apprendre [sujet]` : nouvelle semaine sur un sujet.
- `/apprendre` : reprendre le programme en cours.
- `/apprendre bilan` : point sur tous mes apprentissages.

## Persistance

Programmes et progression sont des fichiers versionnés dans git. Pour les retrouver sur un autre appareil, faire `git pull`. Sans commit + push, un programme reste seulement sur la session où il a été créé.
