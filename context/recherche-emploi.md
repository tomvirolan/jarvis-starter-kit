# Recherche d'emploi active

> Brief de l'agent recherche d'emploi de Tom. Lu par la commande `/emploi`.
> Objectif : sortir chaque matin les offres pertinentes et préparer les candidatures prêtes à envoyer.

---

## Mes critères

### BRANCHE VISÉE EN PRIORITÉ : hôtellerie-restauration
Tom veut CHANGER DE BRANCHE et aller vers l'hôtellerie (service, bar, restauration, employé polyvalent). C'est son expérience la plus longue et celle qui lui plaît. Il ne veut plus de manutention/logistique. La manutention n'est gardée qu'en DÉPANNAGE, pas comme cible.

### Critères éliminatoires (une offre qui les rate est écartée)
- **Salaire :** 1 600 € net/mois minimum (soit ~2 050 € brut/mois, ~24 600 € brut/an)
- Pour l'hôtellerie (cible principale) : **le week-end travaillé est accepté** (nature du métier).

### Préférences (ne jettent pas l'offre, mais la font remonter en tête)
- Grande-Terre (Pointe-à-Pitre, Les Abymes, Le Gosier, Sainte-Anne, Saint-François, Le Moule, Morne-à-l'Eau, Petit-Canal, Port-Louis, Anse-Bertrand)
- Hors BTP

### Organisation des résultats
- **Bloc A - Hôtellerie-restauration (PRIORITAIRE) :** serveur, barman/commis de bar, employé de restauration, plongeur, employé polyvalent hôtellerie, équipier, étage/réception. Week-end accepté.
- **Bloc B - Dépannage (semaine) :** manutention/polyvalent avec week-end libre, seulement en secours. À ne montrer qu'en second.

---

## Mon profil (pour adapter CV et lettres)

- **Tom Virolan**, Gaillarbois, Sainte-Anne (Guadeloupe)
- 0690 08 61 72 / viroltommy22@gmail.com
- **Permis B, véhiculé** (peut se déplacer sur toute la Grande-Terre)
- Langues : français, créole

### Atouts (par ordre de priorité)
- **Hôtellerie / service (À METTRE EN AVANT) :** service à l'assiette, accueil et relation client, service au bar, plonge, travail en cadence en village vacances haut de gamme à clientèle internationale (Club Med)
- **Secondaire :** expérience de livraison et contact client (PTMC), à garder discret
- **Qualités :** ponctuel, dynamique, esprit d'équipe, sociable, polyvalent

### Expériences
- **Chauffeur-livreur / cariste** - PTMC - juin 2025 à juin 2026 (livraison matériaux, cariste, conduite d'engins)
- **Serveur** - Club Med - 2024 à mai 2025 (accueil, service à l'assiette, prise de commandes)
- **Employé polyvalent hôtellerie** - Club Med - 2024 à mai 2025 (serveur, bar, plonge)
- **Menuisier** - apprentissage - 2021-2022
- **Disponibilité : immédiate**
- CV de base rédigé dans `context/cv-tom.md` (les agents l'adaptent par offre)

### Formation
- BAC PRO TMA - Lycée Louis Delgrès - 2019-2022
- Licence Droit (1 an) - Université des Antilles - 2022-2023

> Note : Tom ne veut plus travailler dans le BTP. Reformuler l'expérience PTMC en compétences transférables (conduite, manutention, rigueur) sans mettre le BTP en avant.
> Pas de CACES, et le passer n'est PAS une priorité pour lui (ne pas reproposer). Il a l'expérience de conduite d'engins mais pas le certificat : sur le CV, assumer "expérience de conduite, pas de CACES" plutôt que lister "cariste" seul.
> Conséquence : cibler manutentionnaire, préparateur de commandes, magasinier, employé polyvalent, service/hôtellerie, caissier, agent administratif. Le seuil de 1 600 € net sans qualification réduit le nombre d'offres, viser les employeurs qui paient au-dessus du SMIC.

---

## Sources à surveiller
- **Mails d'alertes dans Gmail (SOURCE PRINCIPALE)** : je reçois beaucoup de newsletters d'offres (Jooble, Jobijoba, Indeed, Hellowork, Meteojob) qui contiennent de vraies offres avec salaire. L'agent les lit à ma place, en extrait les offres, filtre selon mes critères et ne me montre que les bonnes. Ça règle le point faible du sourcing. (Ne pas se désabonner de ces alertes : elles sont le carburant de l'agent. Astuce : régler les critères d'alerte sur l'hôtellerie à la source.)
- **Koann (`koann.app`)** : app de matching emploi implantée aux Antilles (soutiens FEDER, BPI, French Tech, partenariat CNRS). **Canal des offres Adecco Guadeloupe** (`koann.app/pro/adecco-guadeloupe/jobs/`). Le profil se remplit une seule fois et sert pour toutes leurs offres : le compléter à fond en orientant les expériences vers le service et l'accueil (Club Med en premier, PTMC discret) fait remonter le profil dans leur algorithme. Cibler leurs offres de service (agent d'accueil et d'animation touristique, cuisinier, hôte de caisse), pas la livraison.
- **Agences d'intérim (utile en dépannage)** : Fiderim (antilles-guyane.fiderim.fr, agence Baie-Mahault 05 90 32 59 50), Adecco, Randstad, Manpower, Ergos, Geny Intérim, Domino RH, ORCA Travail Temporaire. Toutes à Baie-Mahault / Jarry. Le meilleur canal : je m'inscris une fois, l'agence m'appelle pour les missions. Action clé = m'inscrire dans 4-5 agences (je suis véhiculé, tour physique possible en une matinée avec CV).
- **France Travail** (candidat.francetravail.fr) : la base principale, salaire et contrat souvent affichés
- **Hellowork / Indeed** : salaire souvent visible, offres complémentaires
- **Groupes Facebook / WhatsApp / Instagram / TikTok** : NON automatisable (plateformes fermées, offres souvent en vidéo ou en groupes privés). Tom colle lui-même le texte ou une capture, l'agent 1 (`/collecte`) la normalise.

## Architecture à deux agents
- **Agent 1 - Collecteur (`/collecte`)** : prend les annonces brutes (captures, textes de posts réseaux sociaux/WhatsApp), les normalise en fiches offre, pré-filtre, et les dépose dans `context/offres-collectees.md`.
- **Agent 2 - Candidatures (`/emploi`)** : recherche sur les sources accessibles + traite les offres en attente dans `context/offres-collectees.md`, filtre, classe et prépare les candidatures.

---

## Ce que l'agent produit
1. Recherche des offres du jour sur les sources accessibles
2. Filtre : écarte les offres frauduleuses (voir plus bas) puis celles < 1 600 € net ; sépare **Bloc A (hôtellerie-restauration, prioritaire)** et **Bloc B (dépannage, semaine)**
3. Classe : Grande-Terre + hors BTP en tête du Bloc A
4. Pour chaque offre retenue : lien cliquable, pourquoi elle matche, points à vérifier (horaires/week-end quand non précisés)
5. **Candidature prête à envoyer :** CV adapté à l'offre + lettre de motivation personnalisée
6. Écrit le tout dans une page Notion "Recherche emploi" mise à jour chaque matin

---

## Vigilance : offres frauduleuses (filtre à appliquer AVANT tout le reste)

**Règle de sortie :** un vrai recruteur reçoit le candidat, annonce le salaire et fait signer un contrat **avant** que le moindre euro circule. Toute offre qui inverse cet ordre est écartée sans discussion.

### Signaux disqualifiants (2 signaux ou plus = écarter, 1 seul = signaler à Tom)
- **Forme juridique qui n'emploie pas :** une **SCI** est une structure de détention de patrimoine, elle n'a quasiment jamais de personnel administratif. Idem pour toute société sans effectif déclaré.
- **Embauche sans entretien**, sur simple lecture du CV.
- **Recruteur jamais rencontrable** : « je suis fréquemment en déplacement », contact uniquement par mail.
- **Tâches non décrites**, renvoyées à une « prochaine correspondance ».
- **Ni salaire, ni type de contrat, ni durée** ; « modalités à définir ensemble ».
- **Travail à domicile + horaires libres + « revenu complémentaire »** : combinaison classique.
- **Mail non nominatif** (« Bonjour, » sans le prénom) ou domaine créé récemment.
- **Toute demande de RIB, de virement, d'encaissement de chèque ou de réexpédition de colis.**

### Pourquoi c'est grave
Le schéma le plus fréquent est la **mule financière** : de l'argent d'origine frauduleuse transite par le compte du candidat. C'est **lui** qui est poursuivi pour blanchiment, et sa banque peut clôturer son compte.

### Vérifications à faire avant de répondre à un recruteur inconnu
1. La société sur [annuaire-entreprises.data.gouv.fr](https://annuaire-entreprises.data.gouv.fr) : existe-t-elle, depuis quand, quel code APE, combien de salariés ?
2. L'âge du nom de domaine de l'adresse mail (whois).
3. Appeler le numéro **officiel** trouvé dans l'annuaire, jamais un numéro fourni dans le mail.
4. Un profil LinkedIn au nom du signataire ne prouve rien : les escrocs usurpent des identités de vrais dirigeants.

### Cas de référence rencontré
- **28/08/2026 — « SCI DOMESOR IMMO », Jean-Pierre Domesor, "Chargé(e) de gestion administrative polyvalente" :** arnaque, tous les signaux ci-dessus réunis. Non répondu, signalé, marqué en spam.
- Signalement : [signal-arnaques.com](https://www.signal-arnaques.com) et [cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/arnaques-a-l-emploi).

---

## Limites connues (à dire honnêtement)
- Le sourcing automatique est le maillon faible : France Travail et Hellowork chargent en JavaScript, difficiles à lire proprement. Indeed (via connecteur) sort peu d'offres sur la Guadeloupe.
- "Fermé le week-end" et "horaires du matin" sont rarement des filtres officiels : l'agent les déduit du texte de l'annonce, sans garantie à 100 %. À vérifier avant de candidater.
