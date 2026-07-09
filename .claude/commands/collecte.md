# 📥 /collecte

> Agent 1 - le Collecteur. Prend une annonce brute (capture d'écran, texte copié d'un post Instagram / Facebook / TikTok / WhatsApp) et la transforme en offre propre et structurée, puis la transmet à l'agent 2 (`/emploi`) pour préparer la candidature.

---

## Mission

Quand je lance `/collecte`, je te fournis une ou plusieurs annonces brutes (texte collé ou capture d'écran). Ton rôle : les **normaliser**, pas les chercher (la collecte se fait à la main, voir le brief).

### Étape 1 : Charger le contexte

Lis silencieusement `context/recherche-emploi.md` (mes critères et mon profil).

### Étape 2 : Lire l'annonce brute

- Si je colle du **texte**, analyse-le.
- Si je fournis une **capture d'écran**, lis l'image et extrais le texte de l'annonce.
- Si je fournis **plusieurs** annonces, traite-les une par une.

### Étape 3 : Normaliser en fiche offre

Pour chaque annonce, extrais et structure ces champs. Si une info manque, écris `À demander` (ne jamais inventer) :

```
- Poste :
- Entreprise :
- Lieu / commune :
- Type de contrat :
- Salaire :
- Horaires :
- Week-end travaillé : (oui / non / à vérifier)
- Comment postuler : (mail, téléphone, lien, DM...)
- Source : (Facebook / Instagram / TikTok / WhatsApp / autre)
```

### Étape 4 : Pré-filtre rapide

- Compare aux critères durs : **1 600 € net/mois mini** et **week-end libre hors hôtellerie**.
- Verdict clair : `✅ Retenue`, `⚠️ À vérifier` (info manquante) ou `❌ Écartée` (avec la raison).
- Range l'offre dans le bon bloc : **Bloc A - Semaine** ou **Bloc B - Hôtellerie**.

### Étape 5 : Enregistrer et transmettre

- Ajoute chaque offre `✅ Retenue` ou `⚠️ À vérifier` dans `context/offres-collectees.md` (la boîte de réception partagée avec l'agent 2), avec la date du jour.
- Propose ensuite : *"Je passe ces offres à l'agent candidature ? Lance `/emploi` ou dis oui."* Si je dis oui, enchaîne directement sur la préparation des candidatures (logique de `/emploi`) pour les offres retenues.

---

## Règles importantes
- Ne jamais inventer un salaire, un horaire ou un contact. Info absente = `À demander`.
- Le Collecteur ne cherche pas d'offres tout seul sur les réseaux (impossible techniquement). Il traite uniquement ce que je lui donne.
- Reste factuel et rapide, une fiche par offre.
- Communication en français. Pas de tirets longs (em dashes).
