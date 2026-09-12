# Roadmap, site Tatane Food

> Document de pilotage interne. Établi le 07/09/2026 à partir du brief
> (`brief-site.md`), des audios (`transcriptions-audios.md`) et des réponses au
> questionnaire du 06/09.
>
> **Ce document n'est pas à envoyer au client tel quel.** Il contient les prix de
> revient, les risques et les points de vigilance sur lui.

---

## Le projet en une phrase

Un site de précommande payée en ligne pour un traiteur antillais du 78, service samedi
et dimanche uniquement, pour lui faire gagner les 20 à 30 minutes par client qu'il perd
aujourd'hui entre Snapchat et WhatsApp.

Ce n'est pas un site qui lui amène des clients. C'est un site qui lui rend son temps.
Cette distinction tient toute la vente, et elle vient de sa bouche.

**Volume cible :** 30 à 50 commandes par week-end, plafond assumé de sa capacité.
**Techno :** WordPress + WooCommerce + plugin SumUp Payment Gateway.

---

## Ce que le questionnaire a tranché

Réponses reçues le 07/09 pour les questions 1 à 17. Manquent 18 à 21, les communes, la
carte avec les prix, et l'intégralité du questionnaire design.

| # | Question | Réponse | Conséquence |
|---|---|---|---|
| 1 | Carte changée depuis le flyer 2022 ? | Oui, **trois fois** | Le flyer ne sert plus à rien pour le catalogue |
| 2 | Tresse Royales toujours le produit principal ? | « oui e non » | **Inexploitable, à reposer** |
| 3 | Carte différente chaque semaine ? | Non, seul le riz change | Catalogue fixe + une variable hebdo |
| 4 | Formules ou parts familiales ? | Formules **et offres flash** | Catégorie promo à prévoir |
| 5 | Parcours taille → viande → sauce → suppléments ? | Taille unique, le reste au choix | **Configurateur d'options** |
| 6 | Suppléments payants ? | Oui, **mais offerts à la 1re commande** | Coupon automatique nouveau client |
| 7 | Ouverture des commandes le lundi ? | Le voudrait, fait jeudi/vendredi aujourd'hui | On cale lundi, c'est ce qu'il veut |
| 8 | Date limite jeudi soir ? | Oui | Fermeture automatique jeudi soir |
| 9 | Créneau horaire au choix ? | Oui, **sam 14h-17h, dim 11h-16h** | Plugin de créneaux obligatoire |
| 10 | Livraison payante ? | Oui | **Montant inconnu, à obtenir** |
| 11 | Minimum de commande ? | Oui : 2 plats, ou 2 tresses, ou 1 de chaque | Règle sur mesure, voir Phase 2 |
| 12 | Retrait sur place possible ? | Oui | **Adresse de retrait à obtenir** |
| 13 | Il livre lui-même ? | Lui, parfois un livreur | Les créneaux doivent rester tenables |
| 14 | SumUp au nom de l'entreprise ? | Oui | Bon signe |
| 15 | SIRET ? | Oui, **mais il ferme pour rouvrir** | Voir la section Risques |
| 16 | Paiements en ligne SumUp activés ? | « j'utilise l'appareil ou des liens » | Le compte a du en ligne, reste l'API |
| 17 | Photos correctes des plats ? | « normalement oui » | À voir de ses yeux avant de s'engager |

---

## Phase 0 — Déblocage client

**Travail de Tom : 0 jour. Attente : 1 à 3 semaines. Prix : 0 €.**

Aucune ligne de code avant que ces points soient réglés. Chaque élément manquant ici
coûte plus cher plus tard qu'aujourd'hui.

- [ ] **Son statut juridique.** Il ferme son entreprise pour en rouvrir une. Savoir
      quand, et décider avec lui : on attend la nouvelle structure, ou on construit le
      site en attendant sans le mettre en ligne ? **Décision à prendre avec lui, pas à
      sa place.** C'est le seul point capable de bloquer la mise en ligne à lui seul
- [ ] **Sa carte actuelle, complète, avec les prix du 78.** Elle a changé trois fois.
      Sans elle il n'y a pas de catalogue, donc pas de site
- [ ] **La liste des communes livrées + le tarif de livraison par commune ou par zone.**
      Il confirme que la livraison est payante mais n'a jamais donné le montant
- [ ] **L'adresse et les horaires de retrait sur place.** Il accepte le retrait, on ne
      sait pas où ni quand
- [ ] **Vérification SumUp.** Il utilise le terminal et les liens de paiement. Pour
      WooCommerce il faut l'accès développeur, les clés API. À vérifier ensemble dans
      son back-office SumUp, pas par oui/non
- [ ] **Les photos.** « Normalement oui » n'est pas une réponse. Les voir avant de
      chiffrer la Phase 6
- [ ] **Le questionnaire design**, envoyé et pas encore répondu
- [ ] **Les questions 18 à 21** : photos pro ou téléphone, orthographe Tatane, baseline
      sur le site, et qui met la carte à jour ensuite
- [ ] **Reposer la question 2** : « oui e non » ne veut rien dire, et ça décide de ce
      qu'on met en avant sur la page d'accueil

> **Règle :** tant que la carte et les prix ne sont pas arrivés, ce dossier n'avance
> pas. Ne pas commencer à monter le site « en attendant » pour se donner l'impression
> de travailler.

---

## Phase 1 — Fondations

**1 à 2 jours. 150 à 200 €.**

- [ ] Choisir et acheter le nom de domaine (à sa charge, à son nom)
- [ ] Hébergement mutualisé français (o2switch ou OVH), installation WordPress
- [ ] Installation WooCommerce, réglages boutique : France, euro, TVA selon son statut
- [ ] Thème léger et rapide (Astra ou GeneratePress en version gratuite), pas de
      constructeur lourd
- [ ] Sauvegardes automatiques activées dès le départ

**Dépend de :** rien, sauf le domaine qui suppose le nom définitif (question 19).

---

## Phase 2 — Catalogue et configurateur

**2 à 3 jours. 250 à 350 €.**

Le cœur du site, et le poste le plus lourd. C'est ici que se joue le temps qu'il gagne :
si le client peut composer son plat seul, les allers-retours WhatsApp disparaissent.

- [ ] Créer les produits à partir de sa carte réelle
- [ ] **Le configurateur d'options** : viande, sauce, suppléments payants, sur une
      taille unique. Solution : WooCommerce Product Add-Ons (payant, ~49 $/an) ou
      WPC Product Options (gratuit, suffisant ici). Tester le gratuit d'abord
- [ ] **L'accompagnement de la semaine** (le riz) : un champ qu'il modifie seul en
      trente secondes, sans toucher au reste. À prévoir dès la conception, pas après
- [ ] Catégorie formules + catégorie offres flash, avec des produits qu'il peut
      activer et désactiver seul
- [ ] **Le minimum de commande** : 2 plats, ou 2 tresses, ou 1 de chaque. Aucun réglage
      WooCommerce ne fait ça. Il faut un bout de code sur le hook
      `woocommerce_check_cart_items` qui compte les articles par catégorie et bloque le
      passage en caisse avec un message clair
- [ ] **Les suppléments offerts à la première commande** : coupon automatique
      conditionné au fait que le client n'a aucune commande passée

**Dépend de :** la carte et les prix (Phase 0).

---

## Phase 3 — Précommande et livraison

**2 jours. 250 à 300 €.**

- [ ] **La fenêtre de commande** : ouverture le lundi, fermeture le jeudi soir,
      automatique. Le visiteur qui arrive un vendredi doit comprendre en trois secondes
      qu'il commandera lundi, sans se sentir rejeté
- [ ] **Les créneaux de livraison** : samedi 14h-17h et dimanche 11h-16h, plages
      différentes selon le jour. Plugin Order Delivery Date for WooCommerce
- [ ] **Zones de livraison** par commune du 78, avec le tarif associé
- [ ] **Retrait sur place** en méthode d'expédition séparée, gratuite
- [ ] Bandeau permanent « samedi et dimanche uniquement ». Il le répète cinq fois dans
      son premier audio, c'est le point qu'il veut faire passer
- [ ] Page consignes et zones de livraison, contenu fourni par lui

**Dépend de :** les communes et les tarifs (Phase 0), le catalogue (Phase 2).

---

## Phase 4 — Paiement SumUp et obligations légales

**1,5 jour. 200 à 250 €.**

- [ ] Installation du plugin SumUp Payment Gateway for WooCommerce
- [ ] Connexion du compte, clés API
- [ ] **Test réel** : une vraie commande à 1 €, payée, puis remboursée. Pas de mise en
      ligne sans ce test
- [ ] CGV, mentions légales, politique d'annulation et de remboursement. Obligatoire
      pour de la vente en ligne, et sa responsabilité autant que celle de Tom
- [ ] Vérifier que les informations légales correspondent à la structure qui encaisse

> **Cette phase dépend entièrement du statut juridique.** S'il ferme son entreprise
> entre-temps, les mentions légales, les CGV et le compte SumUp changent. Ne pas la
> lancer avant d'avoir la réponse de la Phase 0.

**Références :**
- https://www.sumup.com/fr-fr/business-guide/lg/woocommerce/
- https://wordpress.org/plugins/sumup-payment-gateway-for-woocommerce/

---

## Phase 5 — Notification WhatsApp

**1 jour. 150 à 200 €.**

Son besoin le plus explicite, formulé deux fois dans ses audios. Sans ça le système de
précommande ne sert à rien : il faut qu'il sache immédiatement qu'une commande est
tombée.

Trois façons de le faire, avec leur coût réel :

| Solution | Coût récurrent | Fiabilité | Verdict |
|---|---|---|---|
| Plugin WordPress « WhatsApp order notification » | 0 à 30 €/an | Moyenne, dépend de wa.me | À tester en premier |
| Automatisation Make ou n8n vers l'API WhatsApp Business | 10 à 25 €/mois | Bonne | Si le plugin déçoit |
| API WhatsApp Business en direct (Twilio, 360dialog) | Au message + abonnement | Excellente | Surdimensionné pour 50 commandes |

- [ ] Tester la solution plugin en premier, en conditions réelles sur son téléphone
- [ ] **Repli obligatoire, à mettre de toute façon** : notification par mail plus
      l'application mobile WooCommerce, qui envoie une notification push native et
      gratuite. Ça couvre le besoin même si WhatsApp lâche
- [ ] Lui faire valider la notification sur son propre téléphone avant de clore la phase

---

## Phase 6 — Design et contenu

**2 à 3 jours. 250 à 350 €.**

- [ ] Exploiter le questionnaire design pour écrire le prompt Claude Design
      (voir `prompt-claude-design.md`, à mettre à jour avec ses réponses)
- [ ] Générer la maquette, la lui faire valider **avant** de l'intégrer
- [ ] Intégration sur le thème
- [ ] Intégration des photos produits
- [ ] **Trancher la baseline** « L'orgasme culinaire assuré » : la garder dans le logo,
      ne pas l'utiliser comme titre ou accroche ailleurs. Elle peut bloquer des
      diffusions publicitaires et cadre mal avec l'image structurée qu'il dit vouloir.
      Position à lui soumettre, pas à imposer

Son identité est déjà arrêtée : orange vif, rouge, noir, chromé. Marque de street food
frontale, pas traiteur familial discret. Toute direction artistique qui la calme la
trahit.

**Dépend de :** les photos et le questionnaire design (Phase 0).

---

## Phase 7 — Recette, formation, mise en ligne

**1,5 jour. 150 à 200 €.**

- [ ] Commandes de test de bout en bout sur chaque cas :
  - livraison avec créneau samedi, puis dimanche
  - retrait sur place
  - panier sous le minimum, le blocage doit être clair
  - visiteur arrivant hors fenêtre de commande
  - paiement réussi, paiement échoué
  - notification WhatsApp reçue
- [ ] Test sur téléphone, c'est là que ses clients commanderont, pas sur ordinateur
- [ ] **Formation du client, 45 minutes :** voir ses commandes, changer le riz de la
      semaine, activer une offre flash, marquer une commande comme livrée
- [ ] Mise en ligne
- [ ] Deux semaines de suivi rapproché, prévues et annoncées

---

## Après la V1

Non chiffré. Par ordre de priorité réelle.

1. **Fiche Google Business.** C'est de là que vient sa visibilité locale, pas de la
   plateforme. Il croit que Shopify ou WordPress décide de sa visibilité sur Google.
   C'est faux, et c'est à lui expliquer sans le braquer. Une fiche Google bien remplie
   lui apportera plus qu'une refonte
2. **Instagram.** Plus de 1500 abonnés et quasi aucun contenu publié. Réservoir
   inexploité, il le dit lui-même. Prestation évidente à proposer plus tard
3. **Maintenance mensuelle.** Selon la réponse à la question 21 : s'il ne veut pas
   toucher au site, c'est un abonnement mensuel. S'il le fait seul, c'est zéro
4. **Duplication en Guadeloupe.** Il a déjà de la clientèle là-bas et compte y revenir.
   Le site du 78 est son galop d'essai. C'est la vraie raison de construire quelque
   chose de duplicable plutôt que du jetable

**Hors périmètre :** le suivi de livraison en temps réel. Il l'a écarté lui-même. Ne
pas le proposer, ne pas le chiffrer.

---

## Coûts récurrents, à sa charge

À sortir du forfait et à lui annoncer dès le départ, sinon ils deviennent une mauvaise
surprise.

| Poste | Coût |
|---|---|
| Nom de domaine `.fr` | 8 à 12 €/an |
| Hébergement mutualisé | 60 à 120 €/an |
| Plugin créneaux de livraison (version pro si besoin) | 0 à 90 €/an |
| Plugin options produit (si le gratuit ne suffit pas) | 0 à 50 €/an |
| Notification WhatsApp (selon la solution) | 0 à 300 €/an |
| Commissions SumUp | Sur son contrat existant |

**Entre 70 et 570 € par an**, selon les choix. L'écart vient surtout de WhatsApp.

---

## Chiffrage V1

| Phase | Durée | Prix |
|---|---|---|
| 0 — Déblocage | attente | 0 € |
| 1 — Fondations | 1 à 2 j | 150 à 200 € |
| 2 — Catalogue et configurateur | 2 à 3 j | 250 à 350 € |
| 3 — Précommande et livraison | 2 j | 250 à 300 € |
| 4 — Paiement et légal | 1,5 j | 200 à 250 € |
| 5 — Notification WhatsApp | 1 j | 150 à 200 € |
| 6 — Design et contenu | 2 à 3 j | 250 à 350 € |
| 7 — Recette et mise en ligne | 1,5 j | 150 à 200 € |
| **Total** | **11 à 15 jours** | **1 400 à 1 850 €** |

### Découpage en deux lots, recommandé

Il veut tester avant d'investir, il l'a dit clairement. Et un premier chantier de cette
taille se sécurise mieux en deux morceaux.

- **Lot 1 :** phases 1, 2, 3 et 6. Un site complet, catalogue et précommande, sans
  paiement en ligne. Commande validée, paiement à la livraison. **900 à 1 200 €**
- **Lot 2 :** phases 4, 5 et 7. Paiement SumUp, notification WhatsApp, mise en ligne.
  **500 à 650 €**

Le lot 1 est livrable même si son statut juridique n'est pas réglé. Le lot 2 ne l'est
pas. Ce découpage n'est pas commercial, il suit la réalité du dossier.

---

## Risques, sans enrobage

**1. Le changement de SIRET.** Il ferme son entreprise pour en rouvrir une. Entre les
deux, il n'y a plus de structure déclarée qui peut encaisser légalement. Un site de
vente alimentaire en ligne sans structure l'expose, et expose Tom qui l'a mis en ligne.
C'est le risque numéro un, et il est hors de contrôle.

**2. Ses disponibilités instables.** Il a mentionné de lui-même des soucis judiciaires
en cours. Il ne peut s'engager ni sur un rythme ni sur une date. Un projet à 15 jours
de travail peut s'étaler sur trois mois sans que ce soit la faute de personne.
Conséquence : ne pas caler ce chantier comme s'il était la seule chose à faire.

**3. Tom n'a jamais livré de site WooCommerce.** Configurateur d'options, règle de
minimum sur mesure, créneaux de livraison, passerelle de paiement : chacun de ces points
est nouveau. Les durées ci-dessus supposent que ça se passe bien. Compter large, et
apprendre les briques une par une plutôt que de tout découvrir en production. Le lot 1
est aussi un moyen de vérifier que c'est faisable avant de s'engager sur le lot 2.

**4. Le budget n'a jamais été abordé.** Il veut tester avant d'investir lourd. 1 400 €
peut le faire reculer. Mieux vaut le savoir avant d'avoir travaillé trois jours.

---

## À clarifier au prochain échange

- [ ] Question 2, reposée : les Tresse Royales sont-elles le produit phare, oui ou non
- [ ] Le montant des frais de livraison
- [ ] L'adresse de retrait
- [ ] Quand exactement il ferme et rouvre son entreprise
- [ ] Le budget qu'il a en tête, avant de sortir un chiffre
- [ ] Questions 18 à 21
- [ ] La liste des communes et la carte avec les prix, **encore et toujours**
