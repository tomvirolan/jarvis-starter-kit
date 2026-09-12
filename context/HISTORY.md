# Workspace History

> Journal chronologique de toutes les sessions et décisions importantes.
> Le plus récent en haut. Mis à jour automatiquement par Claude.
>
> **Comment ça marche :** Quand je lance la commande `/update` après une session importante, ou quand je raconte un changement significatif, Claude ajoute une entrée ici automatiquement. Je n'ai pas à écrire ce fichier manuellement.

---

## 2026-09-10

### Création de deux nouveaux journaux Notion : Finance et Business
- Sur le modèle du Journal IA existant (routine cloud à 16h), deux nouvelles routines créées :
  - **Journal Finance** (`trig_018dU8hBA9woKdA8D6wVC62b`), tous les jours à 8h (Guadeloupe). Actus marchés/levées de fonds + rubrique fixe "Investisseurs & microboîtes" (exemple concret d'un business angel/VC qui finance une petite structure) + conseil finance actionnable. Rotation de styles : Financial Times, Wall Street Journal, The Economist, Bloomberg, Les Echos, Barron's, MarketWatch. Page Notion parente : "💰 Journal Finance"
  - **Journal Business** (`trig_01KcJjuxpWFncGiqy4jqLUTG`), tous les jours à 12h (Guadeloupe). Actus/portraits d'entrepreneurs et de nouveaux business qui se lancent. Rotation : Forbes, Entrepreneur, Inc., Fast Company, TechCrunch, Fortune, Bloomberg Businessweek. Page Notion parente : "🚀 Journal Business"
  - Les deux se terminent par une section "Focus Tom" reliée à son ambition d'agence IA. Horaires étalés dans la journée pour ne pas recevoir les 3 journaux (IA à 16h) d'un coup
- **Nouveau, absent du Journal IA actuel : génération automatique d'images.** Découverte en creusant le sujet que les images du Journal IA sont en réalité un atelier manuel séparé (`context/atelier-images.md`, commande `/visuel`, Gemini à la main), jamais branchées sur la routine automatique. Pour ces deux nouveaux journaux, l'image d'en-tête est générée automatiquement dans la routine elle-même (recette fixe par style du jour + sujet du jour, sur le même principe que l'atelier), via l'API Gemini
- Décisions prises avec Tom : Gemini plutôt qu'OpenAI pour les images (cohérent avec son usage existant), WebSearch gardé plutôt que d'ajouter Perplexity (éviter une troisième clé API payante, cohérent avec le principe "budget serré, pas d'abonnements multiples")
- **Reste à faire :** Tom doit créer une clé API Gemini sur ai.google.dev et l'ajouter directement dans les paramètres de chaque routine sur claude.ai (variable `GEMINI_API_KEY`), pas dans le chat. Tant que ce n'est pas fait, les routines publient les pages sans image et le signalent
- Les deux routines ont été testées manuellement une première fois (`RemoteTrigger run`) pour valider la création de page Notion avant de laisser tourner en automatique

---

## 2026-08-31

### Reprise après 7 semaines de pause + tri de deux propositions d'emploi
- Reprise du workspace après une **pause complète du 10 juillet au 31 août**. Aucune activité sur Zilia, les prospects ou la recherche d'emploi pendant cette période. L'état des projets est resté figé au 10/07
- Deux propositions d'emploi reçues par mail ont été analysées :
- **SCI DOMESOR IMMO (Jean-Pierre Domesor), « Chargé de gestion administrative polyvalente », reçu le 28/08 : ARNAQUE.** Schéma de la mule financière. Signaux : une SCI est une structure de détention de patrimoine et n'emploie pas de personnel administratif, embauche sans entretien sur simple lecture du CV, gérant « fréquemment en déplacement » donc jamais rencontrable, tâches renvoyées à une « prochaine correspondance », aucun salaire ni type de contrat, travail à domicile en horaires libres présenté comme « revenu complémentaire », mail non nominatif. Décision : ne pas répondre, signaler (signal-arnaques.com, cybermalveillance.gouv.fr), marquer en spam
- **Koann / Adecco Guadeloupe, « LIVREURS H/F », reçu le 29/08 : LÉGITIME.** Koann est une vraie app de matching emploi implantée aux Antilles (soutiens FEDER, BPI, French Tech, partenariat CNRS), et Adecco Guadeloupe y publie réellement ses offres. Le poste de livreur va en revanche à l'encontre du cap hôtellerie. Décision : compléter quand même le profil Koann pour entrer dans le vivier Adecco, mais viser leurs offres de service (agent d'accueil et d'animation touristique, cuisinier, hôte de caisse) plutôt que la livraison
- **Règle posée pour toute la recherche d'emploi :** un vrai recruteur reçoit le candidat, annonce le salaire et fait signer un contrat avant que le moindre euro circule. Toute offre qui inverse cet ordre est écartée. Critères de détection ajoutés dans `context/recherche-emploi.md` pour que l'agent `/emploi` filtre ce type d'offres
- Correction d'un bug dans `context/recherche-emploi.md` : les blocs A et B étaient inversés entre leur définition et la consigne de tri, l'agent aurait classé les offres à l'envers

### Remise à plat : l'apprentissage et le revenu avant l'agence
- Tom voulait « enfin définir sa niche ». Piste envisagée : automatisation devis/factures. **Écartée après vérification** : marché déjà saturé de logiciels souvent gratuits (Henrri, Facture.net, Tiime, Axonaut, Obat), et surtout **domaine désormais réglementé**. Depuis le 1er septembre 2026 toutes les entreprises assujetties à la TVA doivent recevoir leurs factures via une **Plateforme Agréée** certifiée, et les TPE/PME devront émettre par ce canal au 1er septembre 2027, en format structuré (Factur-X, UBL, CII). Un PDF généré ne sera plus une facture valide : un outil maison serait mort-né
- **Tom dit alors être perdu, et que rien de ce qui a été construit depuis juillet ne lui parle.** Diagnostic posé ensemble :
- **L'IA l'intéresse toujours**, c'est le **créneau** (vendre des chatbots à des salons) qui ne le porte pas. Les 10 idées venaient d'une recherche menée par Claude, pas de son terrain à lui
- **Il ne se sent pas légitime techniquement** : il ne maîtrise pas ce qu'il est censé livrer
- **Il a besoin d'un revenu**, et cette pression empoisonne tout le reste
- **Il n'est PAS bloqué par la vente en face à face.** Atout rare, à préserver
- **Constat de fond assumé, y compris par Claude :** son CLAUDE.md demande un apprentissage structuré depuis le premier jour, or `context/apprentissage-ia.md` faisait 22 lignes avec un seul concept non validé depuis le 30/06, pendant qu'on produisait 1 222 lignes de stratégie, une charte graphique, 13 fichiers de logo et un catalogue de démos. **L'agence a été construite avant les fondations, et produire de la documentation donnait l'illusion d'avancer.** La pause de 7 semaines était le symptôme, pas l'accident
- **Trois décisions prises :**
1. **Revenu par l'emploi en priorité immédiate** (profil Koann à compléter, inscription physique dans 4-5 agences d'intérim). Un salaire ne tue pas le projet, il le rend possible
2. **Apprentissage remis au centre** : 3 à 4 h par semaine, objectif = savoir construire et livrer une automatisation de bout en bout, seul. Pas de théorie sans construction
3. **Zilia en veilleuse assumée**, rien de supprimé (nom, logo, compte Insta conservés). Plus de nouvelles démos ni de documents de stratégie. Seule action ouverte : un message honnête à Karukera Beauty
- **Règle posée : ne pas chercher un nouveau créneau maintenant.** Le choisir sur le papier est exactement ce qui a échoué. Il émergera de ce que Tom prendra plaisir à construire
- Fichiers : `context/CONTEXT.md` réordonné par priorités réelles, `context/apprentissage-ia.md` refondu en parcours, `context/agence/STATUT.md` créé

---

## 2026-07-10

### Identité visuelle Zilia et préparation de la mise en ligne
- **Identité visuelle complète créée et versionnée** dans `context/agence/logo/` : logo principal, déclinaisons monochromes, lockups horizontal et vertical, app icon en dégradé, favicons de 16 à 512 px. Charte graphique dans `context/agence/charte-graphique.md`, bannière Facebook et captures de démos dans `captures-site/`
- **Checklist de publication du site rédigée** (`context/agence/publication-site.md`) : domaine `zilia.fr` vérifié **disponible auprès de l'AFNIC**, registrar retenu **OVHcloud** (~8-9 €/an), hébergement **Netlify** gratuit, email `contact@zilia.fr` en redirection vers Gmail
- **Hostinger écarté :** il affichait faussement `zilia.fr` comme indisponible et poussait `zilia.online` à 0,99 € la première année puis **33,99 €/an au renouvellement**. Piège classique, prendre le `.fr` chez un vrai registrar français
- **Prompt du site vitrine corrigé** : passage à la voix entreprise (« nous ») et suppression de la zone photo
- Fiche de call du prospect Karukera Beauty créée : `context/prospects/karukera-brief-call.md`

---

## 2026-07-09

### Planning de lancement, page Facebook préparée et démo chatbot Luxor
- **Planning de la journée construit et calé dans Google Calendar** (4 blocs enchaînés de 9h00 à 12h15) selon l'ordre des dépendances : identité, domaine, site, réseaux. Voir `context/agence/planning-9-juillet.md`
- **Guide de création de la page Facebook Zilia préparé clé en main** (bio, à-propos, premier post, visuels à uploader, nom d'utilisateur `@zilia.ai`) dans `context/agence/facebook-creation.md`. **La page n'a pas été créée**, tout est prêt à exécuter
- **Démo 2 du catalogue réalisée :** chatbot commerce sur le cas Luxor (`context/demos/luxor-chatbot.html`). Le catalogue passe à 2 démos faites sur 10
- **Prospect Karukera Beauty** (institut esthétique minceur, Petit-Bourg), contacté via Instagram. Angle de vente identifié : elle est déjà équipée en réservation en ligne (Reservio), donc ne pas lui vendre un système de RDV. Son vrai point de douleur est la confirmation manuelle de chaque RDV la veille et les réponses aux clientes. Valeur proposée : assistant WhatsApp/Insta 24/7 + rappels automatiques. Démo WhatsApp cliquable livrée à ses couleurs. Fourchette envisagée : 250-350 € de mise en place + 50-80 €/mois
- **Fiche écosystème IA créée** (`context/ecosysteme-ia.md`) : Claude Code pour construire et automatiser, Perplexity pour la recherche, Gemini en généraliste. Budget serré, pas d'abonnements multiples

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
