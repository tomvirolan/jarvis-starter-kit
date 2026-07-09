# 💼 /emploi

> Agent recherche d'emploi personnalisé de Tom. Sort les offres du jour, les filtre selon mes critères et prépare les candidatures prêtes à envoyer.

---

## Mission

Quand je lance `/emploi`, exécute la séquence complète suivante.

### Étape 1 : Charger mon brief

Lis silencieusement `context/recherche-emploi.md` (mes critères, mon profil, mes sources, le format de sortie). C'est la source de vérité de cet agent.

Si je colle le texte d'une annonce (vue sur Facebook, WhatsApp ou ailleurs) au moment où je lance la commande, traite-la en priorité comme une offre à analyser et à préparer.

**Vérifie aussi la boîte de réception `context/offres-collectees.md`** : ce sont les offres normalisées par l'agent 1 (`/collecte`) en attente de candidature. Traite les offres non encore marquées `[traitée]` en priorité, puis marque-les `[traitée]` une fois la candidature préparée.

### Étape 2 : Rechercher les offres

Cherche les offres du jour sur les sources accessibles :
- **Mails d'alertes dans Gmail (SOURCE PRINCIPALE)** : lis les newsletters d'offres reçues dans la boîte de Tom. Cherche les mails récents des expéditeurs `subscribe@fr.jooble.org`, `contact@jobijoba.com`, `match.indeed.com`, `jobalert.indeed.com`, `emails.hellowork.com`, `meteojob.com` (query type : `newer_than:3d from:(jooble.org OR jobijoba.com OR indeed.com OR hellowork.com OR meteojob.com)`). Ouvre les threads utiles avec `get_thread` pour lire les offres (intitulé, entreprise, lieu, salaire) et extrais celles qui collent au profil.
- **Agences d'intérim** : Fiderim (antilles-guyane.fiderim.fr), Adecco, Randstad, Manpower, Domino RH
- Connecteur Indeed (`search_jobs`), pays `FR`, location "…, Guadeloupe"
- Recherche web sur France Travail et Hellowork Guadeloupe

Concentre-toi sur les postes cohérents avec mon profil : logistique, manutention, cariste, magasinier, préparateur de commandes, agent administratif, hôtellerie, service, postes polyvalents.

### Étape 3 : Filtrer et classer

- Écarte tout poste sous **1 600 € net/mois** (quand le salaire est indiqué). Si le salaire n'est pas affiché, garde l'offre mais signale-le.
- Sépare en **deux blocs** :
  - **Bloc A - Semaine :** postes week-end libre
  - **Bloc B - Hôtellerie :** postes hôtellerie (week-end accepté)
- Dans le Bloc A, remonte en tête les offres Grande-Terre + horaires du matin + hors BTP.

### Étape 4 : Préparer les candidatures

Pour chaque offre retenue (max 3-4 par bloc pour rester lisible) :
- Lien cliquable vers l'offre
- 1 phrase : pourquoi elle me correspond
- Points à vérifier si horaires ou week-end non précisés
- **CV adapté** (reformule mon parcours pour coller à l'offre, BTP en retrait sauf si pertinent)
- **Lettre de motivation** personnalisée à l'entreprise et au poste

### Étape 5 : Écrire dans Notion

Si le connecteur Notion est actif, crée ou mets à jour une page **"Recherche emploi - [date du jour]"** avec les deux blocs et les candidatures. Sinon, présente tout directement ici et propose de l'ajouter à Notion.

---

## Règles importantes
- Sois honnête sur les limites : peu d'offres sortent parfois, les horaires/week-end sont souvent déduits et pas garantis.
- Ne jamais inventer une offre ou un salaire. Si une info manque, dis-le.
- Communication en français, direct et efficace.
- Pas de tirets longs (em dashes).
