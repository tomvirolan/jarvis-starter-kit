# Business plan foulards en soie

Projet de la sœur de Tom : lancer une marque de foulards en soie.
Positionnement visé : international, vente en ligne.
Prestation gratuite. Ouvert le 2 septembre 2026.

**La marque s'appelle Don Angel**, nom retenu le 7 septembre 2026.
Disponibilité à l'INPI encore à vérifier (voir annexe du business plan).

**Où elle en est :** elle explore. Elle veut savoir si son idée tient debout,
elle n'est pas encore sur un dossier bancaire. Le document est donc calibré pour
décider, pas pour convaincre un banquier, même si le dossier complet est là
pour le jour où il servira.

## Les fichiers, dans l'ordre d'utilisation

| Fichier | Rôle |
|---|---|
| `trame-appel.md` | **La prochaine étape.** Trame de conversation pour le brief à l'oral, avec les relances et des zones de notes |
| `Trame-Appel.pdf` | La même en PDF, à imprimer ou à garder ouverte sur le téléphone pendant l'appel. **Usage interne, ne pas envoyer à la cliente** |
| `brief-questionnaire.md` | La même chose en version écrite, si elle préfère répondre par écrit |
| `recherche-marche.md` | Données de marché sourcées, chaque chiffre avec son lien |
| `hypotheses.json` | **Toutes** les hypothèses chiffrées. C'est le seul endroit où l'on modifie un chiffre |
| `previsionnel.py` | Recalcule tout depuis `hypotheses.json` |
| `previsionnel.json` / `previsionnel-tableaux.md` | Résultats produits par le script, ne pas éditer à la main |
| `business-plan.md` | Le document rédigé |
| `generer_bp.py` | Transforme le markdown en PDF |
| `Business-Plan.pdf` | Le livrable, celui qu'on envoie |
| `gen_questionnaire_logo.py` | Questionnaire logo à cases cochables, part du signe astrologique du Lion qu'elle veut faire redessiner |
| `Questionnaire-Logo.pdf` | Le questionnaire logo, à lui envoyer |

## Le cycle de travail

```bash
# 1. changer une hypothese dans hypotheses.json, puis :
python3 previsionnel.py

# 2. reporter les chiffres dans business-plan.md, puis :
python3 generer_bp.py

# le script accepte n'importe quel markdown du dossier :
python3 generer_bp.py trame-appel.md   # -> Trame-Appel.pdf
```

L'option `--sans-garde` produit le PDF sans page de titre, pour insertion dans
un dossier plus large.

## Ce qui bloque aujourd'hui

L'appel de brief n'a pas eu lieu. Les 19 `[À CONFIRMER]` du business plan en
dépendent. Trois d'entre eux comptent bien plus que les autres, et sont
signalés dans la trame d'appel :

1. Ce qui rend sa marque différente d'une autre au même prix.
2. Si elle a déjà une audience quelque part.
3. Combien elle peut mettre, et si c'est de l'argent qu'elle peut perdre.

## Ce que le document recommande aujourd'hui

Ne pas engager les 12 430 € du lancement complet. Faire d'abord un test à
**1 575 €** : 25 pièces, un seul motif, trois mois, rentable dès la douzième
vendue. Chapitre 6 du business plan.
