# /commit

> Commande pour commiter proprement les changements du workspace sur Git, sans risque d'exposer des secrets.

---

## Mission

Quand je lance `/commit`, exécute la séquence suivante :

### Étape 1 : Vérifier l'état du dépôt

Lance `git status` pour voir ce qui a changé. Si le dossier n'est pas encore un dépôt Git, propose d'abord de l'initialiser avec `git init`.

### Étape 2 : Sécurité avant tout

Avant tout staging, vérifie qu'aucun fichier sensible ne va être commité :
- `.env` et toutes ses variantes ne doivent jamais apparaître dans le staging
- Si un fichier suspect est détecté, stoppe et signale-le clairement

### Étape 3 : Me montrer ce qui va être commité

Affiche un résumé lisible des fichiers modifiés/ajoutés/supprimés et demande-moi :

```
Voici ce qui a changé :

[liste des fichiers]

Qu'est-ce qui justifie ce commit ? (Décris en une phrase ce que tu as fait)
```

### Étape 4 : Construire un message de commit clair

À partir de ma réponse, construis un message de commit structuré :
- Ligne 1 : résumé court en français (max 72 caractères), style impératif ("Ajoute", "Corrige", "Met à jour", "Crée")
- Ligne 2 vide
- Lignes suivantes : détails si nécessaire (fichiers impactés, contexte)

Propose-moi le message avant de commiter :

```
Je vais commiter avec ce message :

[message proposé]

C'est bon ?
```

### Étape 5 : Exécuter le commit

Une fois validé :
1. Stage les fichiers appropriés (`git add` ciblé, jamais `git add .` sans vérification)
2. Crée le commit avec le message validé
3. Affiche la confirmation avec le hash du commit

### Étape 6 : Proposer le push (optionnel)

Si un remote est configuré, demande :

```
Commit créé. Veux-tu aussi pusher sur GitHub maintenant ?
```

Si oui, lance `git push`. Si non, arrête là.

---

## Règles importantes

- Ne jamais commiter `.env`, `.env.local` ou tout fichier contenant de vraies clés
- Toujours montrer un plan et attendre validation avant d'agir
- Préférer un `git add` ciblé par fichier plutôt que `git add -A`
- Si le workspace n'est pas initialisé en dépôt Git, proposer `git init` en premier
- Communication en français
- Pas de tirets longs (em dashes)
