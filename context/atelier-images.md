# Atelier images — mes recettes de visuels

> Créé le 2026-09-01, séance 2 du tour d'horizon (registre « Créer du visuel »).
> Sert de mémoire à la commande `/visuel`.

---

## Le principe, en deux lignes

Un modèle d'image **ne laisse jamais un trou vide, il le remplit au hasard**. Écrire un prompt, ce n'est pas être poétique, c'est boucher les trous avant qu'il les bouche à ma place.

Et pour une série (comme mon journal quotidien), le prompt se coupe en deux :

- **La recette** : ce qui ne bouge jamais pour ce style. Papier, palette, cadrage, traitement. C'est elle qui porte l'identité.
- **Le sujet du jour** : le seul paragraphe qui change à chaque édition.

Même recette + sujet différent = deux images qui viennent visiblement du même journal. Testé et vérifié le 2026-09-01.

---

## L'ossature d'un prompt d'image

Six blocs, plus l'interdit :

| Bloc | La question |
|------|-------------|
| Sujet | Qu'est-ce qu'on voit ? |
| Scène | Il se passe quoi, où, à quel moment ? |
| Cadrage | On regarde d'où, dans quel format ? |
| Lumière | Quelle ambiance lumineuse ? |
| Style | Photo, illustration, gravure, quelle palette ? |
| Format | Quelles proportions, quelle zone laissée libre ? |
| **Négatif** | Ce qu'on ne veut surtout pas voir |

**Le négatif le plus utile pour un en-tête de journal : « aucun texte, aucune lettre, aucun chiffre, aucun logo ».** Les modèles d'image écrivent très mal, le texte généré est presque toujours du charabia.

---

## Les 7 recettes du Journal IA

Une par jour, calées sur la rotation de styles de ma routine Notion de 16h.

Chaque recette se colle **telle quelle**, suivie du paragraphe « Au centre : ... » qui change selon l'actu du jour.

### Lundi — New York Times ✅/❓ à tester

```
Bandeau horizontal très large pour l'en-tête d'un grand quotidien américain.
Photographie en noir et blanc, style photojournalisme, sur fond de papier
journal blanc cassé légèrement texturé, grain d'impression visible.
Palette strictement noir, blanc et gris, aucune couleur.

Au centre : [SUJET], photographié de dessus, éclairage naturel contrasté,
ombres marquées.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

### Mardi — Financial Times ✅ validé le 2026-09-01, corrigé le même jour (v2)

```
Bandeau horizontal très large pour l'en-tête d'un journal financier.
Sur fond de papier journal couleur saumon rosé, légèrement texturé,
grain d'impression visible. Style sobre et sérieux, palette saumon,
gris ardoise et noir, aucune couleur vive.

Imprimée sur le papier, en arrière-plan, une courbe boursière simple :
une seule ligne fine gris ardoise qui monte de la gauche vers la droite,
sans grille, sans axes, sans repères.

Au centre : [SUJET] posé à plat sur le papier, photographié de dessus,
éclairage doux et diffus.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

> Le paragraphe de la courbe est l'ajout de la v2, **testé et validé le 2026-09-01** : la courbe sort propre et régulière maintenant qu'elle est commandée. Voir « Ce qui rate » : en v1 le modèle l'inventait tout seul, correcte deux fois sur trois puis dégénérée en gribouillage.
>
> **C'est la recette de référence.** La reprendre au mot près tous les mardis.

### Mercredi — Wall Street Journal ❓ à tester

```
Bandeau horizontal très large, style gravure de presse à l'ancienne.
Dessin au trait noir sur papier blanc, entièrement fait de fines hachures
serrées, façon portrait gravé de la presse financière américaine.
Aucune photo, aucun aplat de couleur, uniquement du trait.

Au centre : [SUJET], vu de face, gravé dans ce même style de hachures.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

### Jeudi — The Guardian ❓ à tester

```
Bandeau horizontal très large, illustration graphique moderne en aplats
de couleur, sans dégradé ni texture. Palette bleu nuit profond, jaune vif
et rouge, sur fond clair. Formes simples et géométriques, style éditorial
contemporain.

Au centre : [SUJET], stylisé en formes simples dans cette palette.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

### Vendredi — The Economist ❓ à tester

```
Bandeau horizontal très large, illustration conceptuelle de couverture
de magazine économique. Style collage graphique légèrement décalé,
un rouge vif dominant sur fond blanc et gris, formes découpées nettes.
L'image doit exprimer une idée, pas décrire une scène réaliste.

Au centre : [SUJET], traité comme une métaphore visuelle en collage.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

### Samedi — Le Monde ❓ à tester

```
Bandeau horizontal très large, illustration au trait fin et élégant,
style presse française. Dessin à l'encre sur papier blanc, rehaussé
d'une seule couleur d'accent bleu-gris. Beaucoup de blanc, composition
aérée et sobre.

Au centre : [SUJET], dessiné au trait fin avec cet accent bleu-gris.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

### Dimanche — Washington Post ❓ à tester

```
Bandeau horizontal très large, photographie documentaire de presse.
Tons désaturés, palette gris bleuté et beige, lumière naturelle un peu
grise, forte profondeur de champ. Ambiance sérieuse et institutionnelle.

Au centre : [SUJET], photographié à hauteur d'œil, lumière naturelle.

Aucun texte, aucune lettre, aucun chiffre, aucun logo.
```

---

## Ce que j'ai appris à la pratique

- **2026-09-01 —** « une image pour mon journal » sort n'importe quoi : Gemini a inventé une personne en train d'écrire, alors que je n'avais jamais parlé de personnage. Ce qui n'est pas dit est inventé.
- **2026-09-01 —** Commander explicitement un détail le rend fiable. La courbe boursière, une fois écrite dans la recette, sort propre à chaque génération, alors qu'inventée elle sortait au hasard. **Un prompt plus long mais plus précis vaut mieux qu'un prompt court qu'on relance dix fois.**
- **2026-09-01 —** La séparation recette / sujet marche vraiment. Puce électronique puis téléphone à cadran avec la même recette Financial Times : deux images qui viennent visiblement du même journal, seul l'objet au centre change.

## Ce qui rate

- **2026-09-01 — La courbe fantôme (recette Financial Times v1).** Sur la puce et le téléphone, le modèle avait ajouté de lui-même une courbe statistique en fond, plutôt réussie. Sur la balance, la même courbe est devenue du gribouillage illisible.

  **La cause :** je ne l'avais jamais demandée. « Journal financier » appelle un graphique dans la tête du modèle, il en a inventé un. **Ce qui est inventé n'est pas reproductible** : il le réussit ou le rate au hasard d'une image à l'autre.

  **La règle qui en sort :** dès qu'un détail me plaît sur une image, il faut l'écrire dans la recette. Tant qu'il n'y est pas, il ne m'appartient pas. Deux sorties possibles à chaque fois, jamais de troisième : l'interdire dans le négatif, ou le commander explicitement.

  **Le correctif :** ajout du paragraphe de la courbe en v2, décrite au minimum (une seule ligne, montante, sans grille ni axes). Une seule ligne changée, pour savoir ce qui a fait la différence.

---

## Où je génère

**Gemini** (gratuit, déjà dans mon écosystème). ChatGPT en secours. Le même prompt donne un résultat différent selon le modèle : si une recette ne rend rien de bon dans l'un, l'essayer dans l'autre avant de la réécrire.
