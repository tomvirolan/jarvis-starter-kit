# Workspace History

> Journal chronologique de toutes les sessions et décisions importantes.
> Le plus récent en haut. Mis à jour automatiquement par Claude.
>
> **Comment ça marche :** Quand je lance la commande `/update` après une session importante, ou quand je raconte un changement significatif, Claude ajoute une entrée ici automatiquement. Je n'ai pas à écrire ce fichier manuellement.

---

## 2026-07-07

### Cap business IA : 10 idées + lancement d'un catalogue de démos vendeuses
- Tom part de zéro sur le business IA. Question de fond : comment gagner de l'argent avec l'IA. Recadrage : l'argent vient d'un client qui a un problème, l'IA est l'outil ; la compétence rare c'est la vente, pas la technique
- Recherche mondiale menée et filtrée par la réalité guadeloupéenne (marché ~400k hab., porté par le tourisme, TPE/artisans peu digitalisés, BTP à éviter). Modèle retenu : agence d'automatisation IA (AAA), spécialisée, tarifs locaux 150-600 € + 50-200 €/mois
- 10 idées de business documentées dans `context/business-ia-idees.md`. Points de départ conseillés : #1 standard vocal, #2 chatbot (déjà Luxor), #5 sites vitrines (déjà Burgouz/AURUM)
- Décision stratégique de Tom : construire une **maquette de démo vendeuse pour chacune des 10 idées** (catalogue de vente niveau 1), transformable en MVP réel quand un client signe (niveau 2)
- Démo 1 réalisée et validée par Tom (style approuvé) : standard téléphonique IA, cas Salon Karukéra au Gosier, appel joué en direct à l'écran. Rangée dans `context/demos/01-standard-telephonique-ia.html`
- En attente : Tom veut changer le nom du produit (ex-« Réponn »). Reste 9 démos à décliner dans le même moule
- Fichiers créés : `context/business-ia-idees.md`, `context/demos/README.md`, `context/demos/01-standard-telephonique-ia.html`

### MVP Alo + bascule vers la vente + naissance de l'agence Karukéra IA
- Démo 1 renommée **Alo** (validé par Tom). Cerveau de l'agent construit et testé dans Retell (agent « Invite unique », voix multilingue faute de voix FR native, transcription à régler en français). Point technique clé validé : FR/EN/ES parfaits, créole en compréhension partielle avec réponse en français
- Décision : ne pas viser un MVP parfait, basculer vers la VENTE. Chemin B choisi (prospection avant de finir le branchement agenda/SMS/numéro)
- Livrables prospection créés dans `context/alo/` : `cerveau-agent.md`, `plan-prospection.md`, `liste-salons-prospection.md` (salons réels + méthode Google Maps), `messages-prospection.md`
- Conseil donné et suivi : ne PAS construire d'outil de scraping Google Maps maintenant (piège du débutant qui fuit la vente). À garder comme futur produit
- **Repositionnement important :** le compte réseaux ne sera pas mono-produit Alo mais la vitrine d'une AGENCE. Nom d'agence validé : **Zilia** (jeu de mots créole : *zil* = l'île + IA, choisi après plusieurs séries de propositions). Logo validé : concept « soleil-réseau » version multicolore (soleil corail + cœur/nœuds lagon), non sauvegardé en fichier à la demande de Tom
- **Point d'honnêteté clé (soulevé par Tom) :** aucun vrai client pour l'instant. Burgouz + AURUM sont des sites FICTIFS (créations d'entraînement), le chatbot Luxor existe mais la gérante n'a PAS donné son accord pour être citée, le Journal Notion est un outil perso. Règle posée : ne jamais nommer un client sans accord, ne jamais faire passer une démo pour un vrai client. Portfolio présenté comme « démos et créations », pas comme références clients
- Fiche agence créée puis révisée pour l'honnêteté : `context/agence/reseaux-sociaux.md` (positionnement, bio, piliers, 5 posts orientés démos). Ancienne fiche Alo marquée comme remplacée

### Lancement public de Zilia + clôture de session
- Logo « soleil-réseau » validé (version multicolore, non sauvegardée en fichier à la demande de Tom)
- Compte Instagram pro **@zilia_ai** créé (logo + bio), **premier post de lancement publié** avec le lieu Guadeloupe. Le Facebook perso « Carl Bee » a été laissé non lié
- Bio finale : « Solutions IA & digitales » (n'exclut ni entreprises ni particuliers) + localisation Sainte-Anne, Guadeloupe
- **Réflexe d'automatisation** demandé par Tom et enregistré en mémoire : repérer en continu le répétitif à industrialiser. Leviers identifiés : gabarit de démo réutilisable, « 1 démo = 1 post », fiche client → prompt d'agent, mini-CRM de prospection. Ne pas sur-automatiser le non-validé
- **Prochaines actions (pour la reprise) :** 2e post = vidéo démo Alo, créer la page Facebook Zilia, lancer la prospection des salons ; puis construire le gabarit de démo réutilisable
- CONTEXT.md mis à jour : agence Zilia ajoutée comme projet phare

---

## 2026-07-06

### Nouvelle recherche d'emploi active + création de l'agent `/emploi`
- Tom lance une recherche d'emploi salarié en parallèle de ses projets IA
- Critères durs : 1 600 € net/mois minimum (révisé depuis 1 800 €), week-end libre hors hôtellerie
- Préférences : horaires du matin, Grande-Terre, hors BTP (il ne veut plus de BTP)
- Cas hôtellerie : expérience significative à valoriser mais tourne le week-end. Décision : l'agent montre deux blocs séparés (semaine / hôtellerie), Tom trie lui-même
- CV reçu et analysé : chauffeur-livreur/cariste (PTMC), serveur (Club Med), menuisier (apprentissage) ; BAC PRO TMA + 1 an Licence Droit ; permis B véhiculé
- Constat honnête : le sourcing automatique est le maillon faible (France Travail/Hellowork en JavaScript, Indeed sort peu d'offres sur la Guadeloupe). Facebook/WhatsApp non automatisables, Tom colle les annonces lui-même
- Fichiers créés : `context/recherche-emploi.md` (brief agent) et `.claude/commands/emploi.md` (commande `/emploi`)
- CONTEXT.md mis à jour : expérience hôtellerie ajoutée, recherche d'emploi ajoutée aux projets

### Changement d'orientation : cap sur l'hôtellerie + création de l'agent 1 `/collecte`
- Tom veut CHANGER DE BRANCHE : il vise désormais l'hôtellerie-restauration en priorité (service, bar, restauration, polyvalent), plus la manutention/logistique (gardée seulement en dépannage). Il ne veut plus de manutention ni de BTP
- Expérience hôtellerie précisée : Club Med, employé polyvalent (serveur, bar, plonge). Disponible immédiatement
- Décision : le CACES n'est pas une priorité pour lui (ne plus le proposer)
- Ajout des agences d'intérim comme source (Fiderim, Adecco, Randstad, Manpower...) mais recentrage vers l'hôtellerie
- Architecture à deux agents finalisée : `/collecte` (agent 1, normalise les annonces réseaux sociaux/WhatsApp) alimente `context/offres-collectees.md`, lu par `/emploi` (agent 2)
- CV de base rédigé et axé hôtellerie : `context/cv-tom.md`
- Fichiers créés : `.claude/commands/collecte.md`, `context/offres-collectees.md`, `context/cv-tom.md`

---

## 2026-07-02

### Nouveau projet : société de location de voitures (SARL)
- Tom envisage de rejoindre comme **associé** une SARL de location de voitures montée à deux avec un partenaire
- Point de vigilance initial levé : la demande de départ était un **prête-nom** (le partenaire ne pouvait "pas encore" créer à son nom). Après clarification, le partenaire accepte un montage transparent à deux et créera la société à son nom
- Choix de forme juridique analysé : SARL retenue (adaptée à 2 associés, charges sociales plus légères, récupération de la TVA, contre la micro-entreprise qui ne permet pas de récupérer la TVA sur l'achat des véhicules)
- Points traités : chômage + création (maintien de l'ARE si pas de rémunération, ARCE, ACRE), création possible en CDD, documents pour créer la SARL
- Fichier créé : `context/projet-location-voiture.md` (checklist documents, étapes, points de vigilance)
- Reste à faire : pacte d'associés, répartition des parts, vérifs (clause d'exclusivité, papier d'impôt), mini business plan chiffré (véhicules + assurance flotte)

---

## 2026-06-23

### Changement de situation professionnelle
- Tom n'est plus chauffeur livreur dans le BTP, il est actuellement sans emploi
- CLAUDE.md et CONTEXT.md mis à jour en conséquence

---

## 2026-05-29

### Installation initiale du Jarvis
- Workspace personnalisé pour Tom, basé à Sainte-Anne (Guadeloupe)
- Profil principal : Employé (chauffeur livreur dans le BTP) avec une ambition entrepreneuriale dans l'IA
- Activité : Chargement de matériaux et de granulats dans le BTP avec service client ; se forme à l'IA en autodidacte (abonné à des chaînes YouTube de vulgarisation, pas créateur)
- Objectifs court terme identifiés : niveau solide en IA, lancer un premier service ou produit IA, dégager ses premiers revenus
- Vision long terme : créer sa propre agence IA, se faire un nom dans le milieu, liberté géographique
- Projets actifs au démarrage : aucun projet précis défini ; priorité à la formation IA

### Correction post-installation
- Précision apportée par Tom : il n'est pas créateur de contenu IA, il est abonné/consommateur de contenu de vulgarisation. Fiches CLAUDE.md et CONTEXT.md corrigées en conséquence.
- Domaine d'aide prioritaire : montée en compétence sur l'IA (apprentissage structuré)
- Style de communication choisi : mixte, adapté au contexte
