# Prompt site vitrine Zilia — à coller dans Claude Design

> Réécrit le 2026-07-09 (Bloc 3) — direction **sombre, tech & premium** (jamais enfantin), version **craft des grands studios + corrections critique**.
> Contacts : email + Instagram + Facebook. Pas de WhatsApp pour l'instant (numéro privé, à ajouter plus tard).
> Astuce : joins dans Claude Design (1) ton logo blanc `logo/zilia-1a-mono-blanc.svg`, (2) tes 2 captures d'inspiration Dribbble, et plus tard (3) tes vraies captures de démos. Une image vaut mille mots. (Pas de photo perso sur le site.)

---

Crée un site vitrine one-page haut de gamme, moderne et responsive (mobile-first), pour mon agence. Rends-le en un seul fichier HTML autonome avec le CSS intégré, sans dépendance externe. Utilise les polices Poppins (titres) et Inter (texte) via Google Fonts.

## Cap de style (le plus important)
Le site doit paraître **tech, très professionnel, haut de gamme, et dégager l'esprit "solutions IA"**. Il ne doit JAMAIS paraître enfantin, ni ludique, ni "template coloré". On vise le niveau de sobriété premium de sites comme **Linear, Vercel, Stripe (mode sombre)**. Base sombre et élégante, énormément d'espace, typographie forte, et la couleur uniquement comme **lueur d'ambiance discrète**, jamais en aplat. En cas de doute : plus sobre, plus sombre, plus adulte.

## Craft (l'esprit des meilleurs studios, appliqué en 1 fichier léger)
Vise le niveau de détail du haut du panier du design, mais reste toujours **rapide, mobile-first et vendeur**. Applique ces principes concrètement :
- **Hiérarchie limpide (Brian Lovin) :** chaque élément a une raison d'être, un seul message par section, une seule action évidente. États de survol ET de focus soignés partout.
- **Précision optique (Rauno Freiberg) :** alignements nets, marges cohérentes et rythmées (échelle d'espacement régulière : 8/16/24/48/96px), équilibre visuel au pixel. Micro-interactions discrètes. Navigation possible au clavier (focus visibles).
- **Mouvement de goût (Emil Kowalski) :** transitions douces (150-300ms, easing naturel type ease-out), apparition des sections au scroll en fondu + léger glissement vers le haut (subtil, jamais tape-à-l'œil). **Respecte `prefers-reduced-motion`** (désactive les animations si l'utilisateur le demande).
- **Minimalisme éditorial (Studio Basique) :** peu d'éléments mais parfaits, grande respiration, typographie généreuse, mise en page qui se lit comme un magazine haut de gamme.
- **Scroll vivant (Locomotive) :** défilement fluide et révélations progressives, réalisées en CSS + IntersectionObserver léger. **Aucune librairie externe.**
- **Profondeur atmosphérique (esprit Active Theory / Resn, sans la lourdeur) :** le fond a de la profondeur (halo, dégradés, lignes de réseau qui réagissent très légèrement au scroll ou à la souris). **Pas de WebGL, pas de 3D lourde, pas de canvas coûteux.**

**Garde-fous non négociables :** un seul fichier HTML autonome, zéro dépendance externe, chargement quasi instantané, impeccable sur mobile. Les animations sont légères et facultatives. **La clarté et la conversion priment toujours sur l'effet.**

## L'agence
- Nom : **Zilia** (de *zil* = l'île en créole + IA)
- Activité : agence de solutions IA et digitales pour les entreprises de Guadeloupe
- Fondateur : Tom, basé à Sainte-Anne, Guadeloupe
- Accroche : « Solutions IA et digitales pour les entreprises de Guadeloupe »
- Ton : premium, tech, humain, local, concret, sans jargon. On parle de temps gagné et de clients qu'on ne perd plus.

## Direction artistique (sombre, tech & premium)
- **Fond dominant : encre `#16203A`** (bleu nuit très foncé), sections de rythme `#1E2A44`. Fonds jamais plats : très léger dégradé ou lueur radiale diffuse pour la profondeur.
- **Texte : blanc ivoire `#FFF7ED`** en principal, gris clair `#A9B4C7` en secondaire.
- **Couleur de marque = lueur d'ambiance seulement.** Le dégradé corail `#FF6F61` → orange `#FFA62B` sert UNIQUEMENT à : le soleil/halo du hero, les fines lignes lumineuses du réseau, un court trait sous certains titres, le point central du logo, éventuellement les grands chiffres. JAMAIS sur les gros boutons, jamais en aplat plein.
- **Turquoise `#17BEBB`** : micro-accent tech très ponctuel (petits points/nœuds actifs du réseau, minuscules détails). Signale l'IA/la data.
- Cartes en **verre dépoli** (fond blanc à très faible opacité ~0.04, fine bordure `rgba(255,255,255,0.08)`), coins arrondis, ombres subtiles.
- Animations discrètes au survol (léger éclaircissement, translation de quelques pixels). Rien de clinquant.

## Boutons (style tech premium, PAS corail)
- **Bouton principal : blanc.** Fond blanc `#FFFFFF`, texte encre `#16203A`, coins arrondis, ombre douce, léger grossissement au survol. Épuré et pro.
- **Bouton secondaire : en verre.** Fond transparent, fine bordure claire `rgba(255,255,255,0.2)`, texte blanc, effet glassmorphism, s'éclaircit au survol.
- Aucun bouton en dégradé corail. La couleur reste dans l'ambiance, pas sur les boutons.

## Direction visuelle (inspirée de mes 2 captures jointes)
Je fournis deux références Dribbble. Reproduis leur **esprit et leur finition**, adaptés à MES couleurs. Note : tu codes en HTML/CSS/SVG, donc recrée les effets en code (dégradés, lueurs, lignes lumineuses), sans photo réaliste.

**De la référence 1 (hero immersif) :**
- Un **hero immersif** avec un grand **halo/soleil en dégradé corail→orange** formant un arc lumineux en haut, comme un lever de soleil (recréé en CSS : dégradés radiaux + flou).
- En dessous, un **réseau de fines lignes lumineuses** (corail/orange, avec quelques nœuds turquoise) qui convergent vers le centre, sur le fond encre. Effet circuit/constellation en SVG ou CSS, subtil, pas chargé.
- Titre **très grand, blanc, centré**. Nav **flottante translucide** (glassmorphism) en haut.
- Autour du hero, des **cartes de services flottantes à fine bordure lumineuse**, reliées visuellement par des traits fins qui brillent.

**De la référence 2 (structure) :**
- Présente services et réalisations en **grille "bento"** (cartes de tailles variées, assemblées harmonieusement, alignées sur une grille propre).
- Une bande de **grands chiffres mis en valeur**, mais HONNÊTES (je débute, donc « 24h/24 », « 4 services clés », « 100% local en Guadeloupe », PAS de faux chiffres de clients).
- **Alterne le rythme** des sections pour éviter la monotonie. Typographie généreuse, accents de couleur seulement sur quelques mots-clés.

## Logo
Icône « soleil-réseau » : cercle central, 8 liaisons vers 8 nœuds en octogone, reliés en réseau. Sur ce site sombre, **le logo est en blanc**. Recrée-le en SVG inline (blanc) dans le header et le footer.

## Structure de la page (dans cet ordre)

1. **Nav** (fond encre translucide, flottante/glassmorphism, **sticky : reste visible au scroll**, fine) : logo blanc + « Zilia » à gauche ; liens Services · Réalisations · À propos · Contact ; à droite un **bouton « Nous contacter » toujours visible** (c'est le CTA de conversion, il suit le scroll). Léger fond/ombre qui apparaît quand on descend.

2. **Hero immersif** (voir direction visuelle réf 1) :
   - Grand titre blanc centré : « L'IA au service des commerces guadeloupéens »
   - Sous-titre gris clair : « Sites web, chatbots, assistants téléphoniques et automatisations. Locale, concrète, à taille humaine. »
   - Bouton principal **blanc** : « Parlons de votre projet » (ancre contact, c'est l'action qui convertit)
   - Bouton secondaire **verre** : « Voir nos réalisations » (ancre réalisations)
   - Halo-soleil dégradé + réseau de lignes lumineuses en fond.

3. **Bande de chiffres** (bento discret, chiffres honnêtes et homogènes, chacun avec un libellé clair) :
   - « 24h/24 » — Vos assistants ne dorment jamais
   - « 4 » — Services clés, du site à l'automatisation
   - « 100% » — Local, conçu en Guadeloupe
   - « < 24h » — Réponse à votre demande (un vrai repère chiffré, pas le mot « Rapide »)

4. **Services** (grille bento, cartes verre dépoli, icône fine turquoise, titre ivoire, 1 phrase grise) :
   - Sites web : « Un site propre et mobile, la vitrine qui donne envie. »
   - Chatbots : « Un assistant qui répond à vos clients 24h/24, même la nuit. »
   - Assistants téléphoniques : « Alo décroche à votre place et prend les rendez-vous tout seul. »
   - Automatisations : « On automatise vos tâches répétitives pour vous faire gagner des heures. »

5. **Réalisations / démos** (bento, honnête) :
   - Titre : « Des démonstrations concrètes de ce que nous réalisons »
   - Intro grise : « Nous lançons notre agence. Voici des exemples et démos que nous avons conçus pour montrer notre savoir-faire, pas des références clients. »
   - 3 cartes élégantes avec un fin badge « Démo » : site vitrine (snack créole), chatbot de boutique, Alo (assistant téléphonique).
   - **Chaque carte a un vrai emplacement image en haut** (ratio 16:10 ou 4:3, coins arrondis, léger zoom au survol) qui recevra une capture réelle. J'ajouterai les images ensuite (`<img>` avec un `alt` décrivant la démo).
   - **Fallback élégant si l'image manque :** un fond dégradé sombre discret avec, en petit, l'icône du service concerné. **Surtout PAS de texte brut du genre « capture du site snack »** : c'est laid et ça fait chantier. Un emplacement propre qui a l'air fini même sans photo.

6. **Pourquoi Zilia** (section de rythme `#1E2A44`) : 3 arguments, chacun avec un court trait lumineux : « Local, nous connaissons la Guadeloupe » · « Concret, des outils qui rapportent » · « À taille humaine, on parle directement ».

7. **Comment ça marche** (3 étapes, grands chiffres en dégradé corail→orange comme accent) : 1. On parle de votre besoin · 2. Nous concevons la solution · 3. Vous gagnez du temps et des clients.

8. **À propos de Tom** (l'humain, ton chaleureux, SANS photo) :
   - Bloc de texte **centré et resserré** (largeur limitée, ~600px max), pas de colonne vide à côté. Éviter tout grand vide.
   - Petit label « À propos » en turquoise, titre « Derrière Zilia, il y a Tom », puis le texte : jeune entrepreneur guadeloupéen passionné d'IA, qui aide les commerces locaux à passer au numérique simplement.
   - Pour habiller sans photo : un léger halo dégradé en fond ou une signature manuscrite « Tom » en accent. Sobre et premium.
   - **Aucun cadre photo, aucune vignette, aucune zone d'upload dans cette section (surtout PAS de bloc « Photo de Tom » ni « browse files »).** Zéro conteneur image : juste le bloc de texte centré, habillé par le halo ou la signature. Si tu as l'idée d'y mettre un emplacement image, ne le fais pas.

9. **Contact** (section soignée, halo dégradé en fond) :
   - Titre : « Un projet en tête ? » · Sous-titre : « Écrivez-nous, nous répondons vite. »
   - Bouton principal **blanc** : « Écrire à contact@zilia.fr » (`mailto:contact@zilia.fr`)
   - Liens réseaux visibles : Instagram `https://instagram.com/zilia_ai` et Facebook (placeholder `#`, à activer bientôt)
   - Localisation : « Sainte-Anne, Guadeloupe »

10. **Footer** (encre le plus sombre) : logo blanc, « Zilia · Solutions IA & digitales · Guadeloupe », icônes Instagram + Facebook, année.

## Contraintes
- Totalement responsive, impeccable sur mobile (majorité des visiteurs sur mobile).
- La couleur reste une **lueur d'ambiance** (halo, lignes réseau, traits, chiffres). Jamais sur les gros boutons, jamais en aplat.
- Boutons principaux blancs, secondaires en verre. Boutons et liens réseaux bien cliquables.
- Pas de WhatsApp pour l'instant.
- Pas de fausses logos de clients, pas de faux témoignages, pas de faux chiffres : on assume les démos comme des démos.
- Textes en français, sans tirets longs (em dashes).

## Finitions premium (soigne particulièrement)
- Échelle typographique nette : hero très grand, titres de section grands, corps confortable, line-height aéré.
- Espacement vertical généreux et cohérent entre les sections.
- Boutons : arrondis, ombre douce, animation de survol subtile (pas de dégradé corail).
- Fonds de section jamais plats : léger dégradé ou lueur radiale pour la profondeur.
- Cohérence parfaite des arrondis, espacements et styles de survol sur tout le site.
- Mouvement : mêmes durées et easings partout ; apparitions au scroll subtiles ; **respect de `prefers-reduced-motion`**.
- Accessibilité : contrastes suffisants sur le fond sombre, focus visibles au clavier, images avec `alt`.
- Performance : code propre, pas de librairie externe, chargement instantané, impeccable sur mobile.
