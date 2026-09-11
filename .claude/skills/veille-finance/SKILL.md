---
name: veille-finance-contextualisee
description: Skill pour effectuer un journal de veille financière quotidien. Quand l'utilisateur demande "fais-moi le point sur la finance", "les cours du marché", "les news finance", "où en sont les marchés", ou utilise la commande /finance, cette skill prend le relais pour rapporter l'état des marchés actions et indices (CAC 40, S&P 500, Nasdaq, grandes valeurs), les mouvements du jour et les actualités financières marquantes, le tout filtré selon le contexte de l'utilisateur (CONTEXT.md).
---

# Skill : Journal de Veille Financière

## Mission

Rapporter chaque jour l'essentiel de la finance : le cours des marchés, les mouvements notables et les actualités financières qui comptent. L'objectif est de donner à l'utilisateur une lecture claire et rapide de l'état des marchés, sans jargon inutile, avec le contexte qui explique pourquoi ça bouge.

Périmètre par défaut : **marchés actions et indices** (vue générale).

---

## Phase 1 : Charger le contexte de l'utilisateur

Avant toute recherche, lire pour comprendre qui est l'utilisateur :

1. `context/CONTEXT.md` (qui il est, ses objectifs, ses projets)
2. `context/HISTORY.md` (les sujets actifs des sessions récentes)

Repérer en interne :
- Les **actifs suivis en priorité** s'ils sont listés (section dédiée dans CONTEXT.md)
- Le **niveau financier** de l'utilisateur, pour adapter le vocabulaire
- Tout lien entre son activité ou ses projets et un secteur financier (ex : BTP, matériaux, matières premières)

Par défaut, si aucun actif précis n'est suivi, couvrir une **vue générale des marchés**.

---

## Phase 2 : Effectuer la recherche

Utilise les outils de recherche web disponibles (web_search) pour récupérer les données du jour ou de la dernière séance.

**Stratégie de recherche :**
- 3 à 5 recherches ciblées maximum
- Privilégier les données de la dernière séance de bourse (moins de 24 à 48 heures)
- Couvrir 3 blocs :
  1. **Indices majeurs** : CAC 40, S&P 500, Nasdaq, Dow Jones, Euro Stoxx 50
  2. **Mouvements notables** : plus fortes hausses et baisses, valeurs qui font l'actualité
  3. **Actualités financières** : décisions de banques centrales, résultats d'entreprises, événements macro qui pèsent sur les marchés

**Exemples de queries :**
- "clôture CAC 40 S&P 500 Nasdaq aujourd'hui"
- "marchés actions actualité du jour"
- "résultats entreprises annonces bourse cette semaine"

Si l'utilisateur suit des actifs précis (listés dans CONTEXT.md), ajouter une recherche dédiée pour chacun.

---

## Phase 3 : Vérifier et cadrer les chiffres

Règles strictes sur les données chiffrées :

- **Ne jamais inventer un cours, un pourcentage ou une variation.** Si la recherche ne donne pas le chiffre, le dire.
- Toujours préciser **de quelle séance** vient le chiffre (ex : "clôture du 10 septembre").
- Rappeler que les cours peuvent avoir bougé depuis, ce n'est pas du temps réel.
- Distinguer clairement un **fait** (chiffre sourcé) d'une **interprétation** (pourquoi ça bouge).

---

## Phase 4 : Présenter le journal

Présente la veille sous ce format exact :

```
💹 Ton journal finance du [date du jour]

Données de la dernière séance disponible. Ce n'est pas du temps réel.

---

📊 Les indices

- CAC 40 : [niveau] ([+/- %])
- S&P 500 : [niveau] ([+/- %])
- Nasdaq : [niveau] ([+/- %])
- [autres indices pertinents]

---

🔥 Ce qui bouge

[Mouvement 1 : valeur ou secteur, variation, et pourquoi en 1 ligne]
[Mouvement 2]

---

📰 L'actu qui compte

[Actualité financière marquante 1 avec source]
[Actualité financière marquante 2 avec source]

---

🧭 À retenir

[1 à 2 phrases de synthèse : la tendance générale du jour, sans conseil d'investissement]
```

---

## Règles importantes

- **Pas de conseil d'investissement.** Ne jamais dire d'acheter ou de vendre. Rapporter et expliquer, pas conseiller.
- **Chiffres sourcés uniquement.** Ne jamais inventer un cours ou une variation.
- **Toujours dater la séance** et rappeler que ce n'est pas du temps réel.
- **Vulgariser** : expliquer les termes techniques en une incise courte quand ils apparaissent.
- **Rester synthétique** : maximum 1 page, c'est un journal quotidien, pas un rapport d'analyste.
- **Pas de tirets longs** (em dashes) dans les réponses.
- **Communication en français systématique**.

---

## Si les données ne sont pas disponibles

Si la recherche ne donne pas de données fiables (marchés fermés, pas de source récente), sois honnête :

```
💹 Ton journal finance du [date]

Je n'ai pas pu récupérer de données de séance fiables aujourd'hui (marchés fermés ou sources indisponibles). Je te fais le point dès que les marchés rouvrent.
```

Mieux vaut dire "je n'ai pas la donnée" que d'inventer un chiffre.
