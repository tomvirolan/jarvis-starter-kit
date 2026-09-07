#!/usr/bin/env python3
"""Calcule le previsionnel du business plan vetements NPB a partir de hypotheses.json.

Usage :
    python3 previsionnel.py

Produit deux fichiers a cote :
    previsionnel.json          les resultats bruts
    previsionnel-tableaux.md   les memes resultats en tableaux markdown

Aucun chiffre n'est ecrit en dur ici. Pour changer une hypothese, modifier
hypotheses.json et relancer.
"""

import json
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
H = json.loads((DOSSIER / "hypotheses.json").read_text(encoding="utf-8"))

ANNEES = ("an1", "an2", "an3")
SCENARIOS = ("prudent", "realiste", "optimiste")
PRODUITS = ("tshirt", "sacoche", "sweat")


def eur(x):
    return f"{round(x):,}".replace(",", " ") + " EUR"


def eur2(x):
    """Deux decimales : les postes unitaires se jouent aux centimes."""
    return f"{x:,.2f}".replace(",", " ").replace(".", ",") + " EUR"


def pct(x):
    return f"{100 * x:.0f} %"


# --------------------------------------------------------------------------
# Marge unitaire, produit par produit
# --------------------------------------------------------------------------


def marge_unitaire(nom):
    """Detaille la marge sur une piece vendue."""
    p = H["produits"][nom]
    prix_ttc = p["prix_vente_ttc"]
    prix_ht = prix_ttc / (1 + H["tva"])

    couts = {cle.replace("cout_", "").replace("_", " "): valeur
             for cle, valeur in p.items()
             if cle.startswith("cout_")}
    couts.update({cle.replace("_", " "): valeur
                  for cle, valeur in H["cout_variable_commun"].items()
                  if not cle.startswith("_")})

    total = sum(couts.values())
    return {
        "libelle": p["libelle"],
        "moq": p["moq"],
        "prix_vente_ttc": prix_ttc,
        "prix_vente_ht": prix_ht,
        "details_couts": couts,
        "cout_variable_total": total,
        "marge_brute": prix_ht - total,
        "taux_marge": (prix_ht - total) / prix_ht,
    }


MARGES = {nom: marge_unitaire(nom) for nom in PRODUITS}


# --------------------------------------------------------------------------
# Investissement de lancement
# --------------------------------------------------------------------------


def investissement_initial():
    """Frais engages avant la premiere vente, hors marchandise."""
    return {cle.replace("_", " "): v
            for cle, v in H["investissement_initial"].items()
            if not cle.startswith("_")}


def cout_premier_drop():
    """Marchandise du lancement : ce qu'il faut sortir avant d'encaisser."""
    d = H["premier_drop"]
    lignes = {}
    for nom in PRODUITS:
        qte = d.get(f"{nom}_quantite", 0)
        if not qte:
            continue
        p = H["produits"][nom]
        # A la production on paie le vetement et la broderie, pas l'expedition
        # ni les frais de paiement, qui arrivent a la vente.
        unitaire = sum(v for k, v in p.items() if k.startswith("cout_"))
        lignes[nom] = {
            "quantite": qte,
            "cout_unitaire_production": unitaire,
            "total": unitaire * qte,
        }
    return lignes


def besoin_lancement():
    frais = investissement_initial()
    drop = cout_premier_drop()
    total_frais = sum(frais.values())
    total_drop = sum(l["total"] for l in drop.values())
    return {
        "frais_de_lancement": frais,
        "total_frais_de_lancement": total_frais,
        "marchandise": drop,
        "total_marchandise": total_drop,
        "total": total_frais + total_drop,
    }


# --------------------------------------------------------------------------
# Compte de resultat
# --------------------------------------------------------------------------


def charges_fixes(annee, pieces=None):
    """Charges de structure. Les charges conditionnelles ne sont engagees
    que si le volume de l'annee depasse leur seuil de declenchement."""
    seuils = H.get("charges_conditionnelles", {})
    total = 0.0
    for k, v in H["charges_fixes_annuelles"][annee].items():
        if k.startswith("_"):
            continue
        seuil = seuils.get(k)
        if seuil is not None and pieces is not None and pieces < seuil:
            continue
        total += v
    return total


def mix(annee):
    """Repartition des ventes. Le sweat n'existe pas en an 1."""
    r = {k: v for k, v in H["repartition_mix"].items() if not k.startswith("_")}
    if annee == "an1":
        r = dict(r)
        r["tshirt"] += r.pop("sweat")
        r["sweat"] = 0.0
    return r


def annee_resultat(scenario, annee):
    pieces = H["scenarios_ventes"][scenario][annee]
    repartition = mix(annee)

    ca_ht = 0.0
    marge_brute = 0.0
    detail = {}
    for nom in PRODUITS:
        q = round(pieces * repartition.get(nom, 0.0))
        m = MARGES[nom]
        detail[nom] = {
            "pieces": q,
            "ca_ht": q * m["prix_vente_ht"],
            "marge_brute": q * m["marge_brute"],
        }
        ca_ht += detail[nom]["ca_ht"]
        marge_brute += detail[nom]["marge_brute"]

    # Les invendus : de la marchandise produite et jamais vendue.
    cout_moyen_production = (
        sum(detail[n]["pieces"] * sum(v for k, v in H["produits"][n].items()
                                      if k.startswith("cout_"))
            for n in PRODUITS) / pieces if pieces else 0.0
    )
    perte_invendus = pieces * H["taux_invendus"] * cout_moyen_production

    acquisition = ca_ht * H["budget_acquisition_pct_ca"][annee]
    fixes = charges_fixes(annee, pieces)
    resultat = marge_brute - perte_invendus - acquisition - fixes

    return {
        "pieces_vendues": pieces,
        "detail_par_produit": detail,
        "ca_ht": ca_ht,
        "ca_ttc": ca_ht * (1 + H["tva"]),
        "marge_brute": marge_brute,
        "perte_invendus": perte_invendus,
        "budget_acquisition": acquisition,
        "charges_fixes": fixes,
        "resultat": resultat,
    }


def seuil_rentabilite(annee):
    """Nombre de pieces a vendre pour couvrir les charges fixes de l'annee."""
    repartition = mix(annee)
    marge_moyenne = sum(MARGES[n]["marge_brute"] * repartition.get(n, 0.0)
                        for n in PRODUITS)
    cout_moyen = sum(sum(v for k, v in H["produits"][n].items() if k.startswith("cout_"))
                     * repartition.get(n, 0.0) for n in PRODUITS)
    # Chaque piece vendue supporte aussi sa quote-part d'invendus et d'acquisition.
    marge_nette_piece = marge_moyenne - cout_moyen * H["taux_invendus"]
    taux_acq = H["budget_acquisition_pct_ca"][annee]
    prix_moyen_ht = sum(MARGES[n]["prix_vente_ht"] * repartition.get(n, 0.0)
                        for n in PRODUITS)
    marge_nette_piece -= prix_moyen_ht * taux_acq
    fixes = charges_fixes(annee)
    return {
        "marge_nette_par_piece": marge_nette_piece,
        "prix_moyen_ht": prix_moyen_ht,
        "charges_fixes": fixes,
        "pieces": fixes / marge_nette_piece if marge_nette_piece > 0 else None,
    }


def construire():
    return {
        "_source": "Calcule par previsionnel.py a partir de hypotheses.json. Ne pas editer a la main.",
        "marges_unitaires": MARGES,
        "lancement": besoin_lancement(),
        "seuils": {a: seuil_rentabilite(a) for a in ANNEES},
        "scenarios": {s: {a: annee_resultat(s, a) for a in ANNEES} for s in SCENARIOS},
    }


# --------------------------------------------------------------------------
# Sortie markdown
# --------------------------------------------------------------------------


def tableaux(res):
    out = ["# Prévisionnel NPB vêtements, tableaux calculés",
           "",
           "> Généré par `previsionnel.py`. Ne pas modifier à la main.",
           ""]

    out += ["## Marge sur une pièce vendue", ""]
    entete = "| Poste | " + " | ".join(MARGES[n]["libelle"].split(",")[0] for n in PRODUITS) + " |"
    out += [entete, "|---" * (len(PRODUITS) + 1) + "|"]
    postes = []
    for n in PRODUITS:
        for p in MARGES[n]["details_couts"]:
            if p not in postes:
                postes.append(p)
    out.append("| Prix de vente TTC | " + " | ".join(
        eur2(MARGES[n]["prix_vente_ttc"]) for n in PRODUITS) + " |")
    out.append("| Prix de vente HT | " + " | ".join(
        eur2(MARGES[n]["prix_vente_ht"]) for n in PRODUITS) + " |")
    lib = H.get("libelles_postes", {})
    for p in postes:
        out.append(f"| moins {lib.get(p, p)} | " + " | ".join(
            eur2(MARGES[n]["details_couts"].get(p, 0)) for n in PRODUITS) + " |")
    out.append("| **Coût variable total** | " + " | ".join(
        "**" + eur2(MARGES[n]["cout_variable_total"]) + "**" for n in PRODUITS) + " |")
    out.append("| **Marge brute** | " + " | ".join(
        "**" + eur2(MARGES[n]["marge_brute"]) + "**" for n in PRODUITS) + " |")
    out.append("| Taux de marge | " + " | ".join(
        pct(MARGES[n]["taux_marge"]) for n in PRODUITS) + " |")
    out.append("")

    lc = res["lancement"]
    out += ["## Ce que coûte le lancement", "", "| Poste | Montant |", "|---|---:|"]
    lib = H.get("libelles_postes", {})
    for k, v in lc["frais_de_lancement"].items():
        out.append(f"| {lib.get(k, k.capitalize())} | {eur(v)} |")
    out.append(f"| **Sous-total frais** | **{eur(lc['total_frais_de_lancement'])}** |")
    for nom, l in lc["marchandise"].items():
        out.append(f"| Marchandise {nom}, {l['quantite']} pièces à "
                   f"{eur2(l['cout_unitaire_production'])} | {eur(l['total'])} |")
    out.append(f"| **Sous-total marchandise** | **{eur(lc['total_marchandise'])}** |")
    out.append(f"| **TOTAL À SORTIR AVANT LA PREMIÈRE VENTE** | **{eur(lc['total'])}** |")
    out.append("")

    out += ["## Seuil de rentabilité", "",
            "| Année | Marge nette par pièce | Charges fixes | Pièces à vendre |",
            "|---|---:|---:|---:|"]
    for a in ANNEES:
        s = res["seuils"][a]
        pieces = f"{round(s['pieces'])}" if s["pieces"] else "non atteignable"
        out.append(f"| {a.upper()} | {eur2(s['marge_nette_par_piece'])} | "
                   f"{eur(s['charges_fixes'])} | {pieces} |")
    out.append("")

    for s in SCENARIOS:
        out += [f"## Scénario {s}", "",
                "| | An 1 | An 2 | An 3 |", "|---|---:|---:|---:|"]
        r = res["scenarios"][s]
        lignes = [("Pièces vendues", lambda x: str(x["pieces_vendues"])),
                  ("Chiffre d'affaires TTC", lambda x: eur(x["ca_ttc"])),
                  ("Chiffre d'affaires HT", lambda x: eur(x["ca_ht"])),
                  ("Marge brute", lambda x: eur(x["marge_brute"])),
                  ("moins invendus", lambda x: eur(x["perte_invendus"])),
                  ("moins acquisition", lambda x: eur(x["budget_acquisition"])),
                  ("moins charges fixes", lambda x: eur(x["charges_fixes"])),
                  ("**Résultat**", lambda x: "**" + eur(x["resultat"]) + "**")]
        for libelle, f in lignes:
            out.append(f"| {libelle} | " + " | ".join(f(r[a]) for a in ANNEES) + " |")
        out.append("")

    return "\n".join(out)


def main():
    res = construire()
    (DOSSIER / "previsionnel.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    (DOSSIER / "previsionnel-tableaux.md").write_text(tableaux(res), encoding="utf-8")
    print("Ecrit : previsionnel.json et previsionnel-tableaux.md")
    for n in PRODUITS:
        m = MARGES[n]
        print(f"  {n:9s} marge {m['marge_brute']:6.2f} EUR  ({pct(m['taux_marge'])})")
    print(f"  lancement : {eur(res['lancement']['total'])}")
    for s in SCENARIOS:
        r = res["scenarios"][s]
        print(f"  {s:10s} resultat an1 {eur(r['an1']['resultat']):>12s}"
              f"  an3 {eur(r['an3']['resultat']):>12s}")


if __name__ == "__main__":
    main()
