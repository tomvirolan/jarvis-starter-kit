# 🎙️ /podcast

> Mon journal IA, écouté au lieu d'être lu. Prend l'édition Notion la plus récente, la réécrit pour l'oreille, et la fait lire par la voix du jour.
>
> **Le problème qu'il résout :** mon Journal IA sort une belle page Notion tous les jours à 16 h, et je ne la lis pas toujours. Un texte de 9 h en fond sonore, ça s'écoute pendant que je fais autre chose.

**Usage :**
- `/podcast` → prend l'édition la plus récente
- `/podcast hier` → l'édition de la veille
- `/podcast 28 août` → une édition précise

---

## Le concept derrière cette commande

**Un texte pour l'œil n'est pas un texte pour l'oreille.** L'œil saute les titres, les puces et le gras sans les lire. L'oreille, elle, entend tout, et ces repères deviennent du bruit.

Donc cette commande ne **lit** pas l'édition, elle la **réécrit**. C'est l'étape qui fait toute la différence entre un truc pénible et un truc qu'on écoute en conduisant.

## Étape 1 — Récupérer l'édition

La page parente du Journal IA dans Notion :
`377463d9-2d94-816d-a6a0-f31f5fc9ab9d`

La lire, prendre **la dernière édition de la liste** (ou celle demandée), puis la charger à son tour.

**Attention au décalage :** la routine publie à 16 h et j'écoute à 9 h. Le matin, la dernière édition disponible est donc celle **de la veille**. C'est normal, ne pas s'en étonner et le dire dans l'annonce (« ton journal d'hier »).

Ignorer les pages de récapitulatif et celles marquées « À SUPPRIMER » ou « Doublon ».

## Étape 2 — Réécrire pour l'oreille

Écrire un script parlé d'environ **300 à 330 mots**, soit deux minutes à l'oral. Règles :

- **Des phrases, pas de structure.** Aucun titre, aucune puce, aucun tableau, aucun astérisque. Ce qui était un titre devient une transition parlée
- **Trois sujets maximum**, plus le focus personnel. Une édition Notion en contient six ou sept : couper est le travail, pas un raccourci
- **Les noms propres techniques passent mal en synthèse vocale.** « Qwen3.8 Flash » devient « un modèle compact d'Alibaba ». Garder le nom seulement quand il compte vraiment
- **Les chiffres en toutes lettres ou simplifiés.** « 55 % » devient « plus de la moitié ». « 5 $ / million de tokens » ne se dit pas à l'oral, le traduire ou le couper
- **Ouvrir en situant** (« Bonjour Tom, il est neuf heures, voici ton journal du... ») et **fermer sur le focus du jour**, une seule idée à retenir
- Tutoyer, comme quelqu'un assis à côté de moi. Pas un présentateur de journal télévisé

## Étape 3 — Choisir la voix

Une voix par journal, comme il y a une recette visuelle par journal dans `context/atelier-images.md`. Même logique, appliquée au son.

| Jour | Journal | Voix | Débit |
|------|---------|------|-------|
| Lundi | New York Times | `fr-FR-HenriNeural` | normal |
| Mardi | Financial Times | `fr-FR-RemyMultilingualNeural` | normal |
| Mercredi | Wall Street Journal | `fr-FR-HenriNeural` | `+8%` (sec et direct) |
| Jeudi | The Guardian | `fr-FR-DeniseNeural` | normal |
| Vendredi | The Economist | `fr-FR-VivienneMultilingualNeural` | `-8%` (analytique, posé) |
| Samedi | Le Monde | `fr-FR-DeniseNeural` | normal |
| Dimanche | Washington Post | `fr-FR-RemyMultilingualNeural` | `-5%` (ton du dimanche) |

C'est le jour de **l'édition** qui décide, pas le jour où j'écoute.

> Éloïse (`fr-FR-EloiseNeural`) a été écartée le 2026-09-02, Tom ne l'aime pas. Ne pas la réintroduire.

## Étape 4 — Générer l'audio

Écrire le script dans un fichier temporaire, puis :

```bash
export PATH="$HOME/Library/Python/3.9/bin:$PATH"
edge-tts --voice "fr-FR-HenriNeural" --rate="+0%" \
  --file /chemin/script.txt \
  --write-media "podcast/2026-09-02-nyt.mp3"
```

Puis le jouer avec `afplay`.

**L'outil :** `edge-tts`, installé le 2026-09-02 via `pip3 install --user edge-tts`. Gratuit, voix neuronales Microsoft. Il n'est **pas** dans le PATH par défaut, d'où l'export ci-dessus.

**Si edge-tts échoue** (pas de réseau, service indisponible) : le dire franchement et se rabattre sur `say -v Jacques -r 168 -f script.txt`. C'est nettement plus robotique, mais ça marche hors ligne. Ne jamais laisser Tom sans son journal.

## Automatisation : volontairement pas encore faite

Décidé le 2026-09-02 : **je lance `/podcast` à la main**, le temps de voir si j'écoute vraiment tous les matins.

Pour l'automatiser plus tard à 9 h, il faudra : installer Claude Code en ligne de commande (ni `claude`, ni Node, ni Homebrew sur cette machine au 2026-09-02), puis un minuteur système vers 8 h 57. **Contrainte incompressible :** le Mac doit être allumé et connecté à cette heure-là, tout tourne en local.

Si l'habitude tient une semaine, c'est le moment de le faire. Pas avant.

## Étape 5 — Ranger

Les fichiers vont dans `podcast/`, nommés `AAAA-MM-JJ-journal.mp3`. Ce dossier est ignoré par Git : un mp3 par jour ferait grossir le dépôt pour rien.

---

## Règles

- **Ne jamais inventer une actualité.** Le script ne contient que ce qui est dans l'édition Notion. Si une info est douteuse, la couper plutôt que de la lire
- **Deux minutes, pas cinq.** Si le script dépasse 350 mots, couper un sujet. La contrainte de durée est ce qui rend l'outil écoutable
- **Toujours annoncer la date de l'édition** au début, pour que je sache si j'écoute hier ou aujourd'hui
- Écrire en français, sans tirets longs
