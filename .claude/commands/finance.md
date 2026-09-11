# 💹 /finance

> Commande raccourci pour avoir ton journal finance du jour : cours des marchés, mouvements et actu financière.

---

## Mission

Quand je lance `/finance`, exécute la séquence suivante en utilisant la skill **veille-finance-contextualisee**.

### Étape 1 : Charger mon contexte

Lis silencieusement :
1. `CLAUDE.md`
2. `context/CONTEXT.md`
3. `context/HISTORY.md`

Pas besoin de me résumer le contexte. Charge juste pour repérer les actifs que je suis, si j'en ai.

### Étape 2 : Effectuer le journal finance du jour

Lance la skill `veille-finance-contextualisee` avec ces paramètres par défaut :
- Périmètre : marchés actions et indices (CAC 40, S&P 500, Nasdaq, Dow Jones, Euro Stoxx 50)
- Vue : générale, sauf si des actifs précis sont listés dans CONTEXT.md
- Format : journal finance clair et synthétique

### Étape 3 : Présenter le journal

Utilise le format de sortie de la skill. Ne jamais dépasser 1 page.

---

## Règles importantes

- L'objectif, c'est un point finance rapide et fiable, pas un rapport d'analyste
- Pas de conseil d'investissement, jamais. Rapporter et expliquer, pas conseiller
- Ne jamais inventer un cours ou une variation. Toujours dater la séance
- Rappeler que ce n'est pas du temps réel
- Communication en français
- Pas de tirets longs (em dashes)
