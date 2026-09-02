# 🧾 /facture

> Commande pour créer une facture de prestation en PDF, prête à envoyer par mail ou WhatsApp.

---

## Mission

Quand Tom lance `/facture`, produire une facture au format maison, à partir des
éléments qu'il donne, sans jamais inventer une donnée manquante.

Tout se trouve dans `context/factures/` :

| Fichier | Rôle |
|---|---|
| `generer_facture.py` | Le générateur. Ne pas le modifier pour une facture ordinaire |
| `emetteur.json` | Les informations de Tom : nom, SIRET, IBAN, BIC |
| `modele.json` | Le gabarit à copier pour une nouvelle facture |
| `AAAA-NNN.json` | Les données d'une facture émise |
| `Facture-AAAA-NNN-Tom-Virolan.pdf` / `.png` | Les fichiers produits |

---

## Étape 1 : rassembler les éléments

Demander à Tom ce qui manque, et **uniquement ce qui manque** :

1. Le client : raison sociale exacte, et son adresse
2. Pour chaque prestation : la date, le site, le numéro de conteneur, le type
   (40 pieds ou 20 pieds), le prix
3. La date d'émission, s'il veut autre chose que la date du jour

Ne rien remplir au jugé. Si une information manque et que Tom ne l'a pas,
le lui dire au moment de livrer plutôt que de combler le vide.

---

## Étape 2 : vérifier les numéros de conteneur

**Systématique, avant de générer.** Un numéro de conteneur suit la norme ISO 6346 :
quatre lettres, six chiffres, puis un chiffre de contrôle calculé à partir des dix
caractères précédents.

```python
table = {}; v = 10
for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    while v % 11 == 0: v += 1
    table[L] = v; v += 1
val = lambda c: int(c) if c.isdigit() else table[c]
cle = lambda base10: (sum(val(c) * 2**i for i, c in enumerate(base10)) % 11) % 10
# cle("TGBU656373") doit valoir 2 pour que TGBU6563732 soit valide
```

Si la clé ne tombe pas juste, un chiffre est faux. Chercher les numéros valides à
un chiffre près et les proposer à Tom plutôt que d'envoyer un numéro erroné.

Attention aussi aux codes de type ISO dictés à la suite du numéro : `45G1` désigne
un 40 pieds, `22G1` un 20 pieds. Ils ne font pas partie du numéro.

---

## Étape 3 : générer

1. Prendre le numéro de facture suivant : les fichiers `AAAA-NNN.json` déjà présents
   donnent le dernier utilisé. La numérotation doit être continue, sans trou
2. Copier `modele.json` vers `AAAA-NNN.json` et le remplir
3. Lancer la génération :

```bash
cd context/factures && python3 generer_facture.py AAAA-NNN.json
```

Le PDF et le PNG sortent à côté. Ouvrir le PDF pour vérifier le rendu à l'œil.

---

## Étape 4 : livrer

Annoncer à Tom :

- Le récapitulatif des lignes et le total
- Le chemin des deux fichiers, en précisant que le **PDF** est celui à envoyer
  (trombone puis Document sur WhatsApp) et que le **PNG** sert à montrer la facture
  directement dans la conversation
- Tout ce qui reste incertain ou à vérifier avant l'envoi

---

## Point de vigilance sur le SIRET

Tant que `emetteur.json` a un champ `siret` vide, **le dire à chaque facture** :
sans SIRET, le client ne peut pas la comptabiliser, et la prestation relève du
travail dissimulé. Le rappeler une fois, sobrement, sans faire la leçon, puis
produire la facture demandée.

Dès que Tom obtient son numéro, le renseigner dans `emetteur.json` : il apparaîtra
automatiquement sur toutes les factures suivantes.

---

## Références utiles

- Tarifs pratiqués en manutention : 70 € par conteneur 40 pieds, 50 € par 20 pieds
- Client actuel : EURL GRN SERVICE, sites de déchargement IMPEC et SOMAF à Baie-Mahault
- Relancer un client qui n'a pas payé sous deux semaines
