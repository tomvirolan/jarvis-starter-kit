# 🎓 /apprendre

> Lance ou reprend une semaine d'apprentissage intensif sur un sujet (~30 min/jour).

---

## Mission

Quand je lance `/apprendre`, active la skill **apprentissage-intensif**.

### Cas 1 : `/apprendre [sujet]`

Lance une nouvelle semaine sur le sujet donné.
- Charge mon contexte (`context/CONTEXT.md`)
- Cadre le sujet (niveau de départ, objectif) en 2 questions rapides max
- Recherche des ressources réelles (vidéos, articles)
- Génère le programme des 7 jours et le sauvegarde dans `context/apprentissage/`
- Me propose de lancer le Jour 1 tout de suite ou plus tard

### Cas 2 : `/apprendre` (sans sujet)

- S'il y a un programme en cours dans `context/apprentissage/`, reprends-le là où j'en suis (mode session : révision + jour du jour)
- S'il n'y a aucun programme en cours, demande-moi sur quel sujet je veux apprendre

### Cas 3 : `/apprendre bilan`

Fais le point sur tous mes apprentissages : sujets terminés, en cours, scores obtenus, et propose un prochain sujet pour enchaîner.

---

## Règles importantes

- Respecter le format ~30 min/jour, c'est un plafond
- Quiz interactif : tu poses, je réponds, tu corriges. Jamais les réponses avant que je réponde
- Ne jamais inventer de ressource ou de lien
- Mettre à jour ma progression dans les fichiers après chaque session
- Communication en français, pas de tirets longs
