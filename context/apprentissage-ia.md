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

- **2026-09-01 — Ce qui n'est pas dit est inventé.** Un modèle d'image ne laisse jamais un trou vide, il le remplit au hasard. Écrire un prompt, c'est boucher les trous avant lui. **Preuve construite :** « une image pour mon journal » a sorti un personnage jamais demandé ; le même sujet décrit en six blocs a sorti l'image voulue. — *compris*
- **2026-09-01 — Recette fixe + sujet variable = série cohérente.** Sur une production en série, la partie qui ne bouge pas porte l'identité, un seul paragraphe change. **Preuve construite :** même recette Financial Times, une puce puis un téléphone à cadran, deux images visiblement du même journal. — *compris*
- **2026-09-01 — Ce qui est inventé n'est pas reproductible.** Un détail non demandé sort bien deux fois, mal la troisième. Dès qu'un détail plaît, il faut l'écrire, sinon il n'est pas à moi. **Preuve construite :** la courbe boursière fantôme, dégénérée en gribouillage sur la 3e image, puis commandée explicitement en v2. — *compris, et trouvé par Tom lui-même*
- **2026-09-01 — Outil livré :** commande `/visuel` (`.claude/commands/visuel.md`) et carnet `context/atelier-images.md`, 7 recettes dont 1 validée par la pratique.

- **2026-09-02 — Un texte pour l'œil n'est pas un texte pour l'oreille.** Titres, puces et gras sont des repères visuels : l'œil les saute, l'oreille les subit. Un contenu audio se **réécrit**, il ne se lit pas. **Preuve construite :** le même tableau du tour d'horizon lu tel quel (« astérisque astérisque Automatiser, coche Fait ») puis reformulé, entendu à la suite. — *compris*
- **2026-09-02 — La recette de style se transpose d'un média à l'autre.** Une voix par journal, exactement comme une recette visuelle par journal. **Trouvé par Tom lui-même**, sans que je le suggère : c'est la preuve que la brique du 1er septembre est acquise, pas juste comprise. — *à l'aise*
- **2026-09-02 — Outil livré :** commande `/podcast` (`.claude/commands/podcast.md`), qui va chercher l'édition Notion, la réécrit en script de 2 minutes et la fait lire par la voix du jour. `edge-tts` installé, 4 voix neuronales retenues.

## En cours

Tour d'horizon, **séance 4 sur 6 : « Faire parler les chiffres »** (données brutes vers quelque chose de lisible). Les 8 briques démarrent après le tour.

## Notes du coach

- **2026-08-31 — Refonte.** L'ancien journal listait « LLM, en attente de validation » depuis le 30/06, jamais repris. On repart de la brique 1 sans supposer qu'elle est acquise.
- Tom apprend mieux par l'exemple concret et l'analogie, pas par le vocabulaire. Toujours relier à quelque chose qu'il connaît.
- **Ne pas le noyer.** Une notion par séance, vérifiée, puis on avance.
- Point de vigilance : la tentation de repartir sur de la stratégie business dès qu'une brique est finie. Le business revient à la brique 8, pas avant.
- **2026-09-01 — Séance 2, premier 5 du tour.** Le registre visuel l'a attrapé. Signal à retenir, mais un seul registre sur six est fait avec une note : ne pas conclure avant la fin du tour.
- **2026-09-01 — Ce qui a marché pédagogiquement :** j'ai d'abord expliqué avec un tableau de six blocs, il n'a pas compris. J'ai tout repris en le faisant générer deux images avant toute théorie, et il a compris en trente secondes. **Chez Tom, l'expérience vient avant l'explication, systématiquement.** Ne plus jamais commencer par la théorie.
- **2026-09-01 —** Il a repéré seul un détail que je n'avais pas vu (la courbe instable d'une image à l'autre) et en a tiré la bonne conclusion. Il observe bien. Lui laisser trouver plutôt que lui dire.
- **2026-09-02 — Deux 5 d'affilée, et une hypothèse à surveiller.** Les registres 2 et 3 ont tous les deux été construits **sur le Journal IA**. Il se peut donc que ce ne soit pas le registre qui l'attrape, mais **le projet lui-même**. Information importante : ne pas conclure « Tom aime le visuel et la voix » avant d'avoir testé un registre sur un autre terrain. Les séances 4, 5 et 6 doivent porter sur autre chose que le journal, sinon le tour ne mesure plus rien.
- **2026-09-02 — Il refuse le jeu de rôle, il veut construire.** Séance 3 démarrée sur une simulation d'entretien, écartée en trois secondes : « on ne peut pas faire un truc comme tout à l'heure ». Un exercice qui ne laisse pas d'outil derrière lui ne l'intéresse pas. À retenir pour toutes les séances suivantes.
