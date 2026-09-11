# 🌅 /morning

> Commande raccourci pour démarrer votre journée en 30 secondes avec une veille personnalisée.

---

## Mission

Quand je lance `/morning`, exécute la séquence complète suivante en utilisant la skill **recherche-actualites-contextualisees**.

### Étape 1 : Charger mon contexte

Lis silencieusement :
1. `CLAUDE.md`
2. `context/CONTEXT.md`
3. `context/HISTORY.md`

Pas besoin de me résumer le contexte, je le connais. Charge juste pour bien filtrer la veille.

### Étape 2 : Effectuer la veille du jour

Lance la skill `recherche-actualites-contextualisees` avec ces paramètres par défaut :
- Périmètre : actualités IA + actualités de mon secteur d'activité
- Filtre : selon mon contexte chargé
- Format : présentation matinale claire

### Étape 3 : Ajouter un point finance court

Lance la skill `veille-finance-contextualisee` en **version courte** :
- Juste les indices majeurs (CAC 40, S&P 500, Nasdaq) et 1 seule actu finance marquante
- Pas le format complet de la skill, seulement un condensé de 3 à 4 lignes
- Pas de conseil d'investissement, chiffres sourcés uniquement, toujours daté

### Étape 4 : Ajouter le résumé de mon agenda (si possible)

Si un connecteur calendrier (Google Calendar, etc.) est actif :
- Récupère mes événements de la journée
- Présente-les brièvement après la veille

Si aucun connecteur calendrier actif, ne mentionne rien sur l'agenda.

### Étape 5 : Présenter le tout dans un format unique

Format de sortie attendu :

```
☀️ Bonjour. Voici votre matinée.

📰 Votre veille du jour
[Résultat de la skill recherche-actualites-contextualisees]

💹 Le point finance
[Indices majeurs + 1 actu finance marquante, en 3-4 lignes]

📅 Votre agenda du jour (si connecteur disponible)
[Liste des événements de la journée]

🎯 Votre focus suggéré
[1 phrase qui propose le focus principal de la journée basé sur la veille + agenda + projets en cours]

Bonne journée. Je suis prêt à vous aider.
```

---

## Règles importantes

- L'objectif de cette commande, c'est de remplacer 15 minutes de scroll matinal par 30 secondes de lecture utile
- Ne jamais dépasser 1 page de sortie, sinon c'est trop long pour une routine matinale
- Si quelque chose n'est pas disponible (pas de connecteur calendrier par exemple), ne pas le mentionner, juste passer à la section suivante
- Communication en français
- Pas de tirets longs (em dashes)
