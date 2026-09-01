# Parcours d'apprentissage IA de Tom

> Tenu par la skill `coach-apprentissage-ia` (commande `/apprendre`).
> Refondu le 2026-08-31 : le journal précédent était resté vide (1 concept en 2 mois) pendant qu'on construisait l'agence. On remet l'apprentissage au centre.

---

## L'objectif, en une phrase

**Savoir construire et livrer une automatisation IA de bout en bout, tout seul.**

Pas « comprendre l'IA » (trop vague), pas « connaître les LLM » (de la culture générale). Savoir faire. C'est ça qui règle le sentiment de ne pas être légitime, et c'est ça qui permettra de vendre plus tard sans bluffer.

## Les règles du parcours

1. **Pas de théorie sans construction.** Une brique n'est validée que quand Tom a fabriqué quelque chose avec. Lire ou écouter ne compte pas.
2. **Rythme : 3 à 4 h par semaine**, en séances courtes (45 min à 1 h). La régularité bat l'intensité.
3. **On construit pour Tom d'abord**, pas pour un client imaginaire. Un outil qui lui sert vraiment, il le finit. Une démo pour un prospect fictif, il l'abandonne.
4. **Le créneau reste ouvert.** On observe ce qu'il prend plaisir à construire. C'est ça qui désignera la niche, pas une étude de marché.
5. **Une brique = une chose qui marche**, même moche, même minuscule.

---

## Avant les briques : le tour d'horizon

**Étape 0, en cours :** `context/tour-horizon-ia.md`.

Les 8 briques ci-dessous sont le bon socle technique, mais elles sont **génériques**. Enchaîner 8 étapes sans savoir ce qui m'attire, c'est le risque de décrocher une deuxième fois, comme en juillet.

Donc : d'abord six séances dans six registres très différents de l'IA (automatiser, créer du visuel, faire parler, les chiffres, fabriquer un outil, voir), une chose construite à chaque fois. Ensuite seulement, **les briques sont réordonnées et leurs exemples réorientés** vers le registre qui m'a attrapé.

Le socle ne change pas. Le chemin pour y arriver, si.

---

## Niveau global

Débutant. Utilise l'IA au quotidien, sait faire produire des choses par Claude, mais **n'a pas encore construit d'automatisation par lui-même**. Ne sait pas ce qu'il y a sous le capot.

---

## Le parcours (8 briques)

Ordonné du concret vers l'abstrait. Chaque brique se valide par une construction.

| # | Brique | Ce que Tom construit pour valider | Statut |
|---|--------|-----------------------------------|--------|
| 1 | **Ce qu'est vraiment un LLM** et pourquoi il se trompe (tokens, prédiction, hallucination, contexte) | Faire échouer un modèle exprès, expliquer pourquoi avec ses mots | À faire |
| 2 | **Le prompt qui marche** : rôle, contexte, contraintes, exemples, format de sortie | Un prompt réutilisable qui produit le même résultat de qualité 5 fois d'affilée | À faire |
| 3 | **Chatbot vs agent** : la différence, c'est l'action. Outils, fonctions, boucle d'exécution | Cartographier Alo : qu'est-ce qui est du texte, qu'est-ce qui est une action réelle | À faire |
| 4 | **API et clés** : ce que c'est, comment deux logiciels se parlent, ce qu'est une requête, pourquoi ça coûte | Un premier appel à l'API Claude qui renvoie une réponse | À faire |
| 5 | **Automatisation no-code** (n8n ou Make) : déclencheur, étapes, condition | Une automatisation perso qui tourne toute seule et lui rend un vrai service | À faire |
| 6 | **Brancher l'IA dans une automatisation** : faire lire, trier ou rédiger par le modèle au milieu d'un flux | Le flux de la brique 5, mais avec une étape IA au milieu | À faire |
| 7 | **Connecter un vrai service** (agenda, mail, WhatsApp, base de données) et gérer ce qui casse | Une automatisation qui touche un service réel de Tom, avec gestion d'erreur | À faire |
| 8 | **Déployer et faire tourner en continu** : hébergement, coûts réels, surveillance | Un outil en ligne qui tourne sans que Tom ait à le relancer | À faire |

**À la fin de la brique 8**, Tom sait livrer. C'est le moment de reparler de créneau et de clients, pas avant.

---

## Concepts maîtrisés

_(vide, se remplira brique par brique, avec la preuve construite)_

## En cours

_(rien, la brique 1 démarre à la prochaine séance)_

## Notes du coach

- **2026-08-31 — Refonte.** L'ancien journal listait « LLM, en attente de validation » depuis le 30/06, jamais repris. On repart de la brique 1 sans supposer qu'elle est acquise.
- Tom apprend mieux par l'exemple concret et l'analogie, pas par le vocabulaire. Toujours relier à quelque chose qu'il connaît.
- **Ne pas le noyer.** Une notion par séance, vérifiée, puis on avance.
- Point de vigilance : la tentation de repartir sur de la stratégie business dès qu'une brique est finie. Le business revient à la brique 8, pas avant.
