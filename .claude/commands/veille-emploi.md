# 📬 /veille-emploi

> Le cerveau de mon veilleur d'offres. Ce fichier, ce sont **les étapes** de l'automatisation.
> Il est lancé automatiquement deux fois par jour, mais je peux aussi le lancer à la main avec `/veille-emploi`.
>
> **Le problème qu'il résout :** je reçois environ 20 mails d'alertes par jour (Jobijoba, Indeed, Meteojob, Koann...). Les vraies offres qui me correspondent sont noyées dedans, parfois cachées derrière un titre qui n'a rien à voir. J'en rate.

---

## Étape 1 — Charger mes critères

Lire `context/recherche-emploi.md`, en particulier :
- Les **critères éliminatoires** (1 600 € net/mois minimum)
- Les **blocs A et B** (A = hôtellerie-restauration prioritaire, B = dépannage)
- La section **« Vigilance : offres frauduleuses »**

Ne jamais deviner les critères : ils sont dans ce fichier, et c'est lui qui fait foi.

## Étape 2 — Récupérer les alertes récentes

Chercher dans Gmail les mails d'alertes emploi arrivés **depuis la dernière exécution** (regarder la date en haut de `context/veille-emploi.md` ; si le fichier n'existe pas, prendre les dernières 24 h).

Requête de départ :
`{from:jooble.org OR from:jobijoba.com OR from:indeed.com OR from:hellowork.com OR from:meteojob.com OR from:koann.app OR from:francetravail.fr} newer_than:1d`

**Point clé :** ne pas se fier aux objets des mails. Les titres sont trompeurs (une offre de bagagiste à Sainte-Anne était cachée dans un mail intitulé « megAgence recrute un Commercial Immobilier »). **Ouvrir le contenu** des mails pour aller chercher les offres à l'intérieur.

## Étape 3 — Filtrer (l'étape qui a le plus de valeur)

Écarter, dans cet ordre :

1. **Les arnaques.** Appliquer les signaux de `recherche-emploi.md` : embauche sans entretien, aucun salaire ni contrat, travail à domicile en horaires libres, tâches non décrites, demande de RIB, société dont la forme juridique n'emploie pas (SCI).
2. **Les faux emplois salariés.** Tout ce qui est **indépendant, franchisé, mandataire, agent commercial** (surtout l'immobilier, très présent dans ces alertes) : c'est de la commission, pas un salaire. Écarter.
3. **Hors zone et hors profil.** Basse-Terre lointaine, et tout ce qui demande un diplôme que je n'ai pas (ingénieur, médecin, psychologue, infirmier...).
4. **Le BTP** et la manutention lourde, sauf à mettre en bloc B.
5. **Les doublons.** La même offre revient souvent plusieurs jours de suite et sur plusieurs sites. Une offre = une ligne, avec la date de première apparition.

**Attention aux faux positifs :** dans les mails Meteojob, le bloc « Pour rappel, voici un aperçu de vos critères de recherche » n'est **pas une offre**, c'est le rappel de mes critères. Ne jamais le présenter comme une annonce.

### Signaler les sources mal réglées

Si une source n'envoie **que** du bruit plusieurs fois de suite (par exemple Meteojob qui ne sort que de l'immobilier indépendant parce que le critère « Indépendant / Franchisé » est coché dans mon profil), le dire dans le compte rendu : **« source X à reconfigurer »**. Nettoyer à la source vaut mieux que filtrer indéfiniment.

## Étape 4 — Classer ce qui reste

- **Bloc A — Hôtellerie-restauration (prioritaire) :** serveur, barman, commis de bar, employé polyvalent, équipier, plongeur, bagagiste, réception, étage, agent d'accueil, animation touristique. Week-end accepté.
- **Bloc B — Dépannage :** préparateur de commandes, manutention, magasinier, employé de rayon, caissier, livreur. À ne montrer qu'après le bloc A.

Dans chaque bloc, faire remonter en tête : **Grande-Terre** (Sainte-Anne, Le Gosier, Saint-François, Pointe-à-Pitre, Les Abymes, Le Moule), puis salaire affiché, puis contrat long.

## Étape 5 — Écrire le résultat

Écrire dans `context/veille-emploi.md`, en **remplaçant** le contenu (pas en empilant), avec :

- La **date et l'heure** de l'exécution en haut (elle sert de repère à la prochaine)
- Le **compte rendu du tri** en une ligne : nombre de mails lus, nombre d'offres extraites, nombre écartées et pourquoi
- **Bloc A** puis **Bloc B**. Pour chaque offre : intitulé, employeur, commune, contrat, salaire si affiché, lien, et **une ligne disant pourquoi elle est retenue**
- Une section **« Écartées »** très courte, juste pour que je puisse vérifier que le filtre ne se trompe pas
- Si rien ne sort du bloc A : le dire franchement. Ne jamais gonfler la liste pour faire joli

## Règles

- **Ne jamais inventer une offre.** Si l'information n'est pas dans le mail, écrire « non précisé »
- **Ne pas candidater à ma place.** Le veilleur trie et présente, c'est moi qui décide
- Rester **court** : c'est fait pour être lu en deux minutes le matin. Si le bloc A contient plus de 8 offres, garder les 8 meilleures
- Écrire en français, sans tirets longs
