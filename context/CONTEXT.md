# CONTEXT.md

> Mon contexte personnel et professionnel pour mon Jarvis.
> Ce fichier sera rempli automatiquement lors de l'installation initiale puis mis à jour au fil du temps par Claude.

---

## Qui je suis

- **Prénom :** Tom
- **Âge :** 21 ans
- **Ville / Pays :** Sainte-Anne, Guadeloupe
- **Situation actuelle :** Sans emploi (ancien chauffeur livreur dans le BTP) avec une ambition entrepreneuriale dans l'IA
- **Profil dominant :** Sans emploi, en transition vers l'entrepreneuriat dans l'IA

---

## Ce que je fais

### Activité principale

Je suis actuellement sans emploi. J'étais auparavant chauffeur livreur dans le BTP : chargement de matériaux (palettes de ciment, PPA, palettes de parpaings) et de granulats (sable noir, gravier, mélange), avec une grande dimension service client.

J'ai aussi une expérience significative en hôtellerie et en service (serveur au Club Med, accueil et service à l'assiette), ainsi qu'en menuiserie (apprentissage). Je suis titulaire du permis B et véhiculé.

En parallèle, je me forme à l'IA en autodidacte, notamment en suivant des chaînes YouTube de vulgarisation (je suis abonné, pas créateur).

### Détails selon le profil

**Ancien poste :**
- Poste : Chauffeur livreur
- Entreprise / Secteur : BTP (matériaux de construction)
- Missions principales : Chargement de matériaux et de granulats, service client (chargement de véhicules clients, renseignements)

**Ambition entrepreneuriale :**
- Devenir entrepreneur dans l'IA
- Construire à terme sa propre agence IA

---

## Mes objectifs

### Objectifs court terme (3 à 6 mois)

> Réordonnés le 2026-08-31. L'ordre compte : chaque objectif rend le suivant possible.

1. **Retrouver un revenu** par un emploi salarié, pour travailler sans la pression de la fin du mois
2. **Acquérir un niveau solide et sérieux en IA**, avec un apprentissage structuré (3 à 4 h par semaine)
3. **Savoir construire et livrer une automatisation IA de bout en bout, seul.** C'est ça qui donne la légitimité, pas une stratégie sur le papier
4. Vendre viendra ensuite, quand il y aura une compétence réelle derrière

### Objectifs long terme (1 à 3 ans)

- Créer ma propre agence IA
- Me faire un nom reconnu dans le milieu de l'IA
- Ne plus avoir de contrainte géographique (liberté de lieu)

---

## Mes projets en cours

Liste des projets ou chantiers actifs sur lesquels je veux que Claude m'aide, **par ordre de priorité réel** (réordonné le 2026-08-31).

### 1. Recherche d'emploi active — PRIORITÉ IMMÉDIATE

Je cherche un emploi salarié. Je veux **changer de branche et aller vers l'hôtellerie-restauration** (service, bar, restauration, employé polyvalent), ma plus longue expérience et celle qui me plaît. Je ne veux plus de manutention ni de BTP. Deux agents m'aident : `/collecte` (normalise les annonces des réseaux) et `/emploi` (recherche + prépare les candidatures).

- **Pourquoi c'est la priorité :** un revenu enlève la pression de la fin du mois. On construit mal sous cette pression, c'est ce qui a fait dérailler l'agence
- **Branche visée :** hôtellerie-restauration en priorité ; manutention seulement en dépannage
- **Critères :** 1 600 € net/mois minimum ; week-end travaillé accepté pour l'hôtellerie
- **Préférences :** Grande-Terre, hors BTP
- **Atouts :** expérience Club Med (service, bar, plonge), permis B et véhiculé, disponible immédiatement
- **Sources actives :** alertes mail (Jooble, Jobijoba, Indeed, Hellowork, Meteojob), agences d'intérim, France Travail, et **Koann** (`koann.app`, app de matching implantée aux Antilles, canal des offres Adecco Guadeloupe)
- **Vigilance arnaques :** un vrai recruteur reçoit, annonce le salaire et fait signer un contrat avant que le moindre euro circule. Critères de détection dans `context/recherche-emploi.md`
- **CV de base :** `context/cv-tom.md` (axé hôtellerie) ; **détails et stratégie :** `context/recherche-emploi.md`
- **À faire :** compléter le profil Koann, s'inscrire physiquement dans 4-5 agences d'intérim à Baie-Mahault/Jarry

### 2. Montée en compétence IA — LE VRAI CHANTIER DE FOND

C'est ce que j'ai demandé dès le premier jour et qui a été mis de côté pendant qu'on faisait de la stratégie. On le remet au centre.

- **Objectif :** savoir construire et livrer une automatisation IA de bout en bout, seul. C'est ça qui règle le sentiment de ne pas être légitime
- **Rythme :** 3 à 4 h par semaine, en séances courtes, avec quelque chose de construit à chaque fois
- **Parcours et progression :** `context/apprentissage-ia.md`, tenu par la skill `coach-apprentissage-ia` (commande `/apprendre`)
- **Règle :** pas de théorie sans construction. Une brique est validée quand j'ai fabriqué quelque chose avec

### 3. Agence Zilia (solutions IA) — EN VEILLEUSE ASSUMÉE

Mon agence de solutions IA et digitales : **Zilia** (de *zil*, l'île en créole, + IA). Services : sites web, chatbots, assistants téléphoniques, automatisations. Ancrée en Guadeloupe.

> **Statut au 2026-08-31 : EN VEILLEUSE.** Décidé avec lucidité, pas abandonné. Raison : je ne me sens pas légitime techniquement, le créneau choisi (chatbots pour salons) ne me parle pas, et j'ai besoin d'un revenu d'abord. On a construit l'agence avant les fondations.
>
> **Consigne à Claude :** ne plus produire de nouvelles démos, de fiches marché ni de documents de stratégie pour Zilia tant que la compétence n'est pas là. Voir `context/agence/STATUT.md`. Tout ce qui suit décrit l'état figé au 10 juillet et reste conservé.

- **Identité visuelle :** complète et versionnée (logo « soleil-réseau », déclinaisons mono, lockups, app icon, favicons) dans `context/agence/logo/`. Charte : `context/agence/charte-graphique.md`.
- **Site vitrine :** prompt prêt (`context/agence/prompt-site-vitrine.md`) mais **site pas encore généré ni mis en ligne**. Domaine `zilia.fr` vérifié disponible, **non acheté**. Marche à suivre complète (OVHcloud + Netlify + email pro) : `context/agence/publication-site.md`.
- **Réseaux :** compte Instagram pro **@zilia_ai** (logo + bio), premier post de lancement publié. **Page Facebook non créée**, guide clé en main prêt : `context/agence/facebook-creation.md`. Identité éditoriale : `context/agence/reseaux-sociaux.md`.
- **Produit phare : Alo**, assistant téléphonique IA qui prend les RDV. Démo faite, cerveau testé dans Retell (plateforme choisie). MVP réel (numéro, agenda, SMS) à brancher quand un client signe. Tout dans `context/alo/`.
- **Stratégie :** vendre d'abord (prospection salons de coiffure/instituts), brancher le réel ensuite. Plan, liste de salons et messages dans `context/alo/`.
- **Catalogue :** 10 démos vendeuses prévues, **2 faites** (Alo, chatbot Luxor). Voir `context/business-ia-idees.md` et `context/demos/`.
- **Honnêteté (important) :** pas encore de vrai client. Sites Burgouz/AURUM = fictifs (portfolio de démo). Luxor = démarchage, nom non affichable publiquement. Ne jamais présenter une démo comme un vrai client.
- **Seule action encore ouverte :** un message honnête à Karukera Beauty, qui a pris contact et n'a jamais eu de retour. Le reste (domaine, site, Facebook, prospection) attend.
- **Le créneau reste volontairement ouvert.** Il sera choisi plus tard, à partir de ce que j'aurai pris plaisir à construire en apprenant, pas d'une étude de marché sur le papier. C'est ce qui a échoué la première fois.

### Prospect Luxor (rattaché à Zilia, en veilleuse)

Démarchage de Luxor Superworld, bijouterie en or 18 carats basée à Baie-Mahault (Guadeloupe), pour leur proposer des solutions IA.

- **Contact :** rencontre informelle avec la gérante, qui doit valider l'intérêt avant proposition commerciale écrite
- **Chatbot MVP :** construit sur Typebot, avec horaires, produits, services, contact et un estimateur de rachat d'or
  - Lien : https://typebot.co/luxor-superworld-nv9aw3o
- **Offres envisagées :** MVP chatbot (150-300€) ou formule complète avec WhatsApp/RDV automatisé et suivi mensuel (400-600€)
- **À faire :** valider avec la gérante le vrai taux de marge sur le rachat d'or avant toute mise en production (les chiffres actuels de l'estimateur sont provisoires)

### Prospect Karukera Beauty (rattaché à Zilia)

Institut esthétique minceur à **Petit-Bourg**, contacté via Instagram, intéressé par une solution chatbot. **Le seul prospect qui est venu de lui-même**, et le seul dossier encore actif malgré la mise en veilleuse.

- **Angle de vente :** elle est **déjà équipée en réservation en ligne (Reservio)**, donc ne pas lui vendre un système de RDV. Son vrai point de douleur : elle confirme manuellement chaque RDV la veille et répond elle-même à toutes les questions des clientes
- **Valeur proposée :** assistant WhatsApp/Insta qui répond 24/7 (soins, tarifs, dispos) et gère les rappels/confirmations automatiques de la veille
- **Livré :** démo chatbot cliquable façon WhatsApp, à ses couleurs, avec ses vrais soins et tarifs. Assumée comme une démo scriptée, pas encore l'IA branchée
- **Fourchette envisagée :** 250-350 € de mise en place + 50-80 €/mois
- **Fiche de call complète (questions, objections, sortie de call) :** `context/prospects/karukera-brief-call.md`
- **À faire :** lui envoyer un message honnête (elle attend depuis juillet), puis mener le call

### 4. Projet Société de location de voitures (SARL)

Tom rejoint comme **associé** une SARL de location de voitures, montée à deux avec un partenaire. Montage transparent (les deux apparaissent officiellement, pas de prête-nom).

- **Forme :** SARL (2 associés, charges sociales plus légères, récupération de la TVA sur l'achat des véhicules)
- **Le partenaire** crée la société à son nom ; en CDD qui se termine bientôt, il compte créer et gérer la SARL tout en gardant son chômage (tant qu'il ne se verse pas de rémunération)
- **Détails complets, checklist et points de vigilance :** voir `context/projet-location-voiture.md`
- **À faire :** pacte d'associés écrit, répartition des parts, vérifier la clause d'exclusivité du CDD et le "papier d'impôt" du partenaire, puis un mini business plan chiffré (véhicules + assurance flotte = le vrai coût)

---

## Mes outils et préférences

### Outils que j'utilise au quotidien

Aucun outil ancré dans ma routine quotidienne pour l'instant, mais j'ai déjà manipulé plusieurs outils (Notion, Canva, ChatGPT, etc.).

**Écosystème IA (répartition des tâches entre plusieurs IA) :** voir `context/ecosysteme-ia.md`. Principe : Claude Code pour construire/automatiser, Perplexity pour la recherche, Gemini comme généraliste. Budget serré, pas d'abonnements multiples.

### Style de communication préféré

Un mélange selon le contexte : direct et efficace quand il faut aller vite, plus détaillé et pédagogique quand le sujet le mérite.

### Domaine où j'ai besoin du plus d'aide

Montée en compétence sur l'IA, avec un apprentissage structuré.

---

## Notes importantes

> Cette section se remplira au fil du temps avec les éléments de contexte qui émergent naturellement dans mes sessions avec Claude.

### Leçon du 2026-08-31 (à ne pas oublier)

Entre mai et juillet 2026, on a produit plus de 1 200 lignes de fiches, de stratégies, une charte graphique, 13 fichiers de logo et un catalogue de démos, pour 2 prospects et 0 euro. Puis 7 semaines de pause.

Ce qui s'est passé : **produire de la documentation donnait la sensation d'avancer sans avancer.** Et l'apprentissage que j'avais demandé dès le premier jour est resté à 22 lignes pendant qu'on faisait du business.

- **Le créneau reste ouvert volontairement.** Il viendra de ce que j'aurai aimé construire, pas d'une étude de marché. Chercher une meilleure niche était devenu une façon confortable de repousser le moment d'agir
- **Ce qui ne me bloque pas :** aller démarcher en face à face. Ça, je peux le faire. C'est un atout à garder en tête
- **Consigne à Claude :** si un projet accumule des documents sans résultat concret, le dire franchement au lieu d'en produire un de plus. Une pause longue est un signal à lire
