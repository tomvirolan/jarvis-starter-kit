# 💾 /commit

Dès que cette commande est lancée, exécute immédiatement la séquence suivante sans attendre de confirmation préalable.

## Séquence d'exécution

**1. Vérifie si Git est installé** avec `git --version`. Si Git n'est pas installé, stoppe et indique-le.

**2. Vérifie si c'est un dépôt Git** avec `git status`.

Si ce n'est pas encore un dépôt Git, installe tout automatiquement :
- Lance `git init`
- Crée un `.gitignore` à la racine s'il n'existe pas, excluant : `.env` et variantes, `*.key`, `*.pem`, `.DS_Store`, `node_modules/`, `dist/`, `build/`, `.next/`, `.vscode/`, `.idea/`, `*.log`, `*.tmp`, `coverage/`
- Annonce : "Git initialisé et .gitignore créé. Je continue avec le commit."

**3. Vérifie la sécurité** : si `.env` ou un fichier contenant de vraies clés API apparaît dans les fichiers modifiés, stoppe et signale-le clairement. Sinon, continue.

**4. Affiche les fichiers modifiés** de façon lisible, puis pose cette unique question :

```
Décris en une phrase ce que tu as fait :
```

**5. Dès que tu as ma réponse**, construis un message de commit en français, style impératif, max 72 caractères en première ligne. Propose-le :

```
Je commite avec :
"[message]"

OK ?
```

**6. Dès validation**, stage les fichiers avec `git add` ciblé (jamais `git add -A` sans vérification) et crée le commit. Affiche le hash du commit.

**7. Si un remote est configuré**, demande : "Veux-tu aussi pusher sur GitHub ?"

## Règles

- Démarrer immédiatement à l'activation, sans introduction
- Ne jamais commiter `.env` ou ses variantes
- Communication en français, pas de tirets longs
