# 🎨 /visuel

> Mon générateur de prompts d'images. Je donne une idée, il rend un prompt complet, prêt à coller dans Gemini.
>
> **Le problème qu'il résout :** mon Journal IA sort une édition par jour avec un style de presse différent selon le jour. Sans méthode, je réécris un prompt au hasard chaque matin, je régénère 15 fois, et mes en-têtes n'ont aucun rapport entre eux. Avec les recettes, j'ai l'image que je veux en un ou deux essais, et la série reste cohérente.

**Usage :**
- `/visuel` → prend le style du jour et me demande le sujet
- `/visuel une puce électronique` → sujet donné, style du jour
- `/visuel jeudi : un satellite` → style forcé
- `/visuel libre : une affiche pour la fête de Sainte-Anne` → hors journal, on construit le prompt de zéro

---

## Étape 1 — Charger les recettes

Lire `context/atelier-images.md`. Ce fichier fait foi : les 7 recettes, ce qui a marché, ce qui a raté.

Ne jamais réinventer une recette qui existe déjà. Si elle est marquée ✅ validée, la reprendre **au mot près** : c'est sa stabilité qui fait la cohérence de la série.

## Étape 2 — Identifier le style

Si un jour est donné dans la demande, prendre celui-là. Sinon, **le jour d'aujourd'hui**, selon la rotation de la routine Notion :

| Jour | Style |
|------|-------|
| Lundi | New York Times |
| Mardi | Financial Times |
| Mercredi | Wall Street Journal |
| Jeudi | The Guardian |
| Vendredi | The Economist |
| Samedi | Le Monde |
| Dimanche | Washington Post |

Si la demande commence par `libre :`, il n'y a pas de recette : construire le prompt de zéro avec les six blocs (sujet, scène, cadrage, lumière, style, format) plus le négatif.

## Étape 3 — Trouver le sujet

Si Tom ne donne pas de sujet, le lui demander. **Ne pas l'inventer.**

Une seule exception : s'il dit explicitement de partir de l'actu du jour, proposer 3 objets concrets tirés de l'actualité IA récente, et le laisser choisir. Jamais choisir à sa place.

**Le sujet doit être un objet, pas une idée.** « L'essor des agents autonomes » ne se dessine pas. « Un jeu d'échecs vu de dessus, une pièce en avance sur les autres », si. Traduire toute idée abstraite en objet filmable avant d'écrire le prompt.

## Étape 4 — Assembler et rendre le prompt

Coller la recette, remplacer `[SUJET]` par le sujet du jour. Rendre le prompt **dans un bloc de code, seul, sans commentaire autour**, pour qu'il soit copiable d'un geste.

Puis, en une ligne sous le bloc : rappeler dans quel outil le coller (Gemini) et ce qu'il faut regarder en priorité sur l'image obtenue.

## Étape 5 — Après le retour de Tom

Ne pas passer à autre chose tant qu'il n'a pas dit ce que ça a donné.

- **Si ça marche :** si la recette était marquée ❓, la passer à ✅ dans `context/atelier-images.md` avec la date. Ajouter une ligne dans « Ce que j'ai appris à la pratique ».
- **Si ça rate :** noter dans « Ce qui rate » ce qui n'allait pas et pourquoi, puis corriger la recette. Changer **une chose à la fois** dans le prompt, sinon on ne saura pas ce qui a fait la différence.

---

## Règles

- **Une seule recette change à la fois.** Toucher trois paramètres d'un coup, c'est perdre l'information sur ce qui a marché
- **Toujours garder le négatif** (« aucun texte, aucune lettre, aucun chiffre, aucun logo ») sur les en-têtes : les modèles d'image écrivent du charabia
- **Ne rien promettre que je ne fais pas :** Claude Code ne génère pas d'images. Je produis le prompt, c'est Tom qui génère
- Rendre le prompt et se taire. Pas de paragraphe d'explication avant le bloc
- Écrire en français, sans tirets longs