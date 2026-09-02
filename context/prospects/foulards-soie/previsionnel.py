#!/usr/bin/env python3
"""Calcule le previsionnel financier du business plan a partir de hypotheses.json.

Usage :
    python3 previsionnel.py

Produit deux fichiers a cote :
    previsionnel.json          les resultats bruts, reutilises par le generateur PDF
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


def eur(x):
    """Formate un montant en euros, sans decimale, espace insecable fine."""
    return f"{round(x):,}".replace(",", " ") + " EUR"


# --------------------------------------------------------------------------
# Marge unitaire
# --------------------------------------------------------------------------


def cout_pointe(nom_variante=None):
    """Cout de l'embout en or rose et prix de vente conseille pour cette variante."""
    p = H["pointe_or"]
    nom = nom_variante or p["variante_retenue"]
    v = p["variantes"][nom]
    cout = sum(montant for cle, montant in v.items()
               if cle.startswith("cout_"))
    return nom, v, cout


def marge_unitaire(nom_filiere, nom_variante=None):
    """Detaille la marge sur une piece vendue, pour une filiere donnee."""
    filiere = H["filieres"][nom_filiere]
    nom_pointe, variante, cout_or = cout_pointe(nom_variante)
    prix_ttc = variante.get("prix_vente_ttc_conseille", H["produit"]["prix_vente_ttc"])
    prix_ht = prix_ttc / (1 + H["tva"])
    cv = dict(H["cout_variable_unitaire"])
    cv["fabrication"] = filiere["cout_fabrication_unitaire"]
    cv["pointe en or"] = cout_or
    total_cv = sum(cv.values())
    return {
        "filiere": filiere["libelle"],
        "pointe": variante["libelle"],
        "variante_pointe": nom_pointe,
        "prix_vente_ttc": prix_ttc,
        "prix_vente_ht": prix_ht,
        "details_couts": cv,
        "cout_variable_total": total_cv,
        "marge_brute": prix_ht - total_cv,
        "taux_marge": (prix_ht - total_cv) / prix_ht,
    }


# --------------------------------------------------------------------------
# Compte de resultat
# --------------------------------------------------------------------------


def charges_fixes(annee):
    """Charges reellement fixes. Les cles commencant par _ sont des commentaires."""
    return sum(v for k, v in H["charges_fixes_annuelles"][annee].items()
               if not k.startswith("_"))


def budget_acquisition(annee, ca_ht):
    """Publicite, influence, marches : indexe sur le chiffre d'affaires realise."""
    return ca_ht * H["budget_acquisition_part_du_ca"][annee]


def cout_dirigeante(annee, scenario="realiste"):
    """Cout total employeur de la remuneration que la porteuse se verse."""
    r = H["remuneration_dirigeante"]
    return r[scenario][annee] * (1 + r["taux_charges_sociales"])


def annuite_pret():
    """Annuite constante du pret bancaire, methode classique."""
    capital = H["financement"]["pret_bancaire"]
    if capital <= 0:
        return 0.0
    t = H["pret"]["taux_annuel"]
    n = H["pret"]["duree_annees"]
    if t == 0:
        return capital / n
    return capital * t / (1 - (1 + t) ** -n)


def compte_de_resultat(scenario, nom_filiere):
    m = marge_unitaire(nom_filiere)
    lignes = []
    for annee in ANNEES:
        pieces = H["volumes_pieces"][scenario][annee]
        ca = pieces * m["prix_vente_ht"]
        cv = pieces * m["cout_variable_total"]
        cf = charges_fixes(annee)
        acq = budget_acquisition(annee, ca)
        remu = cout_dirigeante(annee, scenario)
        interets = annuite_pret() * 0.3 if annee == "an1" else annuite_pret() * 0.2
        resultat = ca - cv - cf - acq - remu - interets
        lignes.append({
            "annee": annee,
            "pieces": pieces,
            "chiffre_affaires_ht": ca,
            "cout_variable": cv,
            "marge_brute": ca - cv,
            "charges_fixes": cf,
            "budget_acquisition": acq,
            "remuneration_chargee": remu,
            "interets_emprunt": interets,
            "resultat": resultat,
            "taux_marge_nette": resultat / ca if ca else 0,
        })
    return lignes


# --------------------------------------------------------------------------
# Seuil de rentabilite
# --------------------------------------------------------------------------


def seuil_rentabilite(annee, nom_filiere, scenario="realiste"):
    """Nombre de pieces a vendre pour couvrir toutes les charges de l'annee."""
    m = marge_unitaire(nom_filiere)
    charges = charges_fixes(annee) + cout_dirigeante(annee, scenario) + annuite_pret() * 0.3
    # Le budget d'acquisition suit le CA : il se retranche de la marge unitaire.
    marge = m["marge_brute"] - m["prix_vente_ht"] * H["budget_acquisition_part_du_ca"][annee]
    if marge <= 0:
        return None
    pieces = charges / marge
    return {
        "charges_a_couvrir": charges,
        "marge_par_piece": marge,
        "pieces": pieces,
        "pieces_arrondi": int(pieces) + 1,
        "ca_ht": (int(pieces) + 1) * m["prix_vente_ht"],
        "pieces_par_mois": (int(pieces) + 1) / 12,
    }


# --------------------------------------------------------------------------
# Plan de financement initial
# --------------------------------------------------------------------------


def plan_financement(nom_filiere):
    filiere = H["filieres"][nom_filiere]
    besoins = dict(H["investissement_initial"])
    _, _, cout_or = cout_pointe()
    # Le stock immobilise la soie et les embouts en or.
    stock = H["stock_initial_pieces"] * (filiere["cout_fabrication_unitaire"] + cout_or)
    besoins["Premier stock (%d pieces)" % H["stock_initial_pieces"]] = stock
    besoins["Tresorerie de securite"] = H["tresorerie_de_securite"]
    total_besoins = sum(besoins.values())

    ressources = {
        "Apport personnel": H["financement"]["apport_personnel"],
        "Pret bancaire": H["financement"]["pret_bancaire"],
        "Pret d'honneur ou subvention": H["financement"]["pret_honneur_ou_subvention"],
    }
    total_ressources = sum(ressources.values())
    return {
        "besoins": besoins,
        "total_besoins": total_besoins,
        "ressources": ressources,
        "total_ressources": total_ressources,
        "ecart": total_ressources - total_besoins,
    }


# --------------------------------------------------------------------------
# Test a petite echelle : l'etape 0
# --------------------------------------------------------------------------


def test_petite_echelle():
    """Chiffre le premier pas : une petite serie vendue en direct, sans structure."""
    t = H["test_petite_echelle"]
    filiere = H["filieres"][t["filiere"]]
    pieces = t["pieces"]

    nom_pointe, variante, cout_or = cout_pointe()
    couts = {f"Soie ({pieces} pieces a "
             f"{filiere['cout_fabrication_unitaire']:.0f} EUR)":
             pieces * filiere["cout_fabrication_unitaire"],
             f"Embouts en or ({pieces} a {cout_or:.0f} EUR)": pieces * cout_or}
    couts.update({k: v for k, v in t["postes_annexes"].items() if not k.startswith("_")})
    total = sum(couts.values())

    prix_ttc = variante.get("prix_vente_ttc_conseille", t["prix_vente_ttc"])
    # Vente en direct : ni frais de plateforme ni expedition sur un marche.
    recette_si_tout_vendu = pieces * prix_ttc
    pieces_pour_rentrer = total / prix_ttc

    return {
        "pieces": pieces,
        "filiere": filiere["libelle"],
        "couts": couts,
        "cout_total": total,
        "prix_vente_ttc": prix_ttc,
        "recette_si_tout_vendu": recette_si_tout_vendu,
        "resultat_si_tout_vendu": recette_si_tout_vendu - total,
        "pieces_pour_rentrer_dans_ses_frais": int(pieces_pour_rentrer) + 1,
        "part_du_budget_complet": total / plan_financement(H["filiere_retenue"])["total_besoins"],
        "duree_mois": t["duree_mois"],
    }


# --------------------------------------------------------------------------
# Tresorerie mensuelle annee 1
# --------------------------------------------------------------------------


def tresorerie_an1(scenario, nom_filiere):
    """Suit le solde de tresorerie mois par mois sur la premiere annee."""
    m = marge_unitaire(nom_filiere)
    filiere = H["filieres"][nom_filiere]
    pf = plan_financement(nom_filiere)

    pieces_an = H["volumes_pieces"][scenario]["an1"]
    poids = H["saisonnalite_an1"]["poids"]
    prix_ttc = H["produit"]["prix_vente_ttc"]

    # Couts variables hors fabrication : payes au moment de la vente.
    cv_hors_fab = sum(H["cout_variable_unitaire"].values())

    # Sorties d'investissement : tout au mois 1, sauf le stock.
    invest_m1 = sum(H["investissement_initial"].values())
    _, _, cout_or = cout_pointe()
    cout_piece_stockee = filiere["cout_fabrication_unitaire"] + cout_or
    stock_initial = H["stock_initial_pieces"] * cout_piece_stockee
    reassort = (H["stock_initial_pieces"] * H["reassort_part_du_stock_initial"]
                * cout_piece_stockee)

    cf_mensuel = charges_fixes("an1") / 12
    remu_mensuel = cout_dirigeante("an1", scenario) / 12
    annuite_mensuelle = annuite_pret() / 12

    solde = pf["total_ressources"]
    mois = []
    for i in range(12):
        pieces = pieces_an * poids[i]
        encaissement = pieces * prix_ttc  # TTC encaisse, la TVA est reversee
        tva_reversee = pieces * (prix_ttc - m["prix_vente_ht"])

        decaissement = cf_mensuel + remu_mensuel + annuite_mensuelle
        decaissement += pieces * cv_hors_fab
        decaissement += pieces * m["prix_vente_ht"] * H["budget_acquisition_part_du_ca"]["an1"]
        decaissement += tva_reversee
        if i == 0:
            decaissement += invest_m1 + stock_initial
        if (i + 1) in H["reassort_mois"]:
            decaissement += reassort

        solde += encaissement - decaissement
        mois.append({
            "mois": i + 1,
            "pieces": pieces,
            "encaissements": encaissement,
            "decaissements": decaissement,
            "flux": encaissement - decaissement,
            "solde": solde,
        })
    return {
        "mois": mois,
        "solde_min": min(x["solde"] for x in mois),
        "mois_solde_min": min(mois, key=lambda x: x["solde"])["mois"],
        "solde_fin": mois[-1]["solde"],
    }


# --------------------------------------------------------------------------
# Rendu markdown
# --------------------------------------------------------------------------


def rendre_markdown(res):
    f = res["filiere_retenue"]
    m = res["marges"][f]
    out = []
    a = out.append

    a("# Previsionnel financier")
    a("")
    a("> Genere par `previsionnel.py` a partir de `hypotheses.json`. Ne pas editer")
    a("> a la main : modifier les hypotheses et relancer le script.")
    a("")
    a(f"Filiere retenue pour les projections : **{m['filiere']}**")
    a("")

    a("## 1. Marge sur une piece vendue")
    a("")
    a("| Poste | Europe | Chine |")
    a("|---|---:|---:|")
    me, mc = res["marges"]["europe"], res["marges"]["chine"]
    a(f"| Prix de vente TTC | {eur(me['prix_vente_ttc'])} | {eur(mc['prix_vente_ttc'])} |")
    a(f"| Prix de vente HT | {eur(me['prix_vente_ht'])} | {eur(mc['prix_vente_ht'])} |")
    for poste in sorted(me["details_couts"]):
        a(f"| moins {poste.replace('_', ' ')} | {eur(-me['details_couts'][poste])} "
          f"| {eur(-mc['details_couts'][poste])} |")
    a(f"| **Marge brute par piece** | **{eur(me['marge_brute'])}** "
      f"| **{eur(mc['marge_brute'])}** |")
    a(f"| Taux de marge | {me['taux_marge']:.0%} | {mc['taux_marge']:.0%} |")
    a("")

    a("## 2. Or massif ou plaque : l'arbitrage de la pointe")
    a("")
    a("| | Or 18 carats massif | Plaque or rose |")
    a("|---|---:|---:|")
    o, pl = res["pointes"]["or_18k"], res["pointes"]["plaque"]
    a(f"| Cout de l'embout | {eur(o['cout'])} | {eur(pl['cout'])} |")
    a(f"| Prix de vente conseille | {eur(o['prix_vente_ttc'])} | {eur(pl['prix_vente_ttc'])} |")
    a(f"| Marge brute par piece | {eur(o['marge_brute'])} | {eur(pl['marge_brute'])} |")
    a(f"| Taux de marge | {o['taux_marge']:.0%} | {pl['taux_marge']:.0%} |")
    a(f"| Stock de {H['stock_initial_pieces']} pieces immobilise | "
      f"{eur(o['stock_immobilise'])} | {eur(pl['stock_immobilise'])} |")
    a("")
    a(f"Variante retenue pour tout ce qui suit : **{res['marges'][f]['pointe']}**")
    a("")

    a("## 3. Le test a petite echelle (etape 0)")
    a("")
    t = res["test"]
    a("| Poste | Montant |")
    a("|---|---:|")
    for k, v in t["couts"].items():
        a(f"| {k} | {eur(v)} |")
    a(f"| **Cout total du test** | **{eur(t['cout_total'])}** |")
    a("")
    a(f"- Duree : {t['duree_mois']} mois")
    a(f"- Recette si les {t['pieces']} pieces sont vendues : {eur(t['recette_si_tout_vendu'])}")
    a(f"- Resultat si tout est vendu : {eur(t['resultat_si_tout_vendu'])}")
    a(f"- Pieces a vendre pour rentrer dans ses frais : "
      f"**{t['pieces_pour_rentrer_dans_ses_frais']}** sur {t['pieces']}")
    a(f"- Part du budget de lancement complet : {t['part_du_budget_complet']:.0%}")
    a("")

    a("## 4. Compte de resultat previsionnel sur 3 ans")
    a("")
    for scenario in SCENARIOS:
        a(f"### Scenario {scenario}")
        a("")
        a("| | Annee 1 | Annee 2 | Annee 3 |")
        a("|---|---:|---:|---:|")
        cr = res["comptes_resultat"][scenario]
        a("| Pieces vendues | " + " | ".join(str(x["pieces"]) for x in cr) + " |")
        a("| Chiffre d'affaires HT | " + " | ".join(eur(x["chiffre_affaires_ht"]) for x in cr) + " |")
        a("| Couts variables | " + " | ".join(eur(-x["cout_variable"]) for x in cr) + " |")
        a("| Marge brute | " + " | ".join(eur(x["marge_brute"]) for x in cr) + " |")
        a("| Charges fixes | " + " | ".join(eur(-x["charges_fixes"]) for x in cr) + " |")
        a("| Budget d'acquisition | " + " | ".join(eur(-x["budget_acquisition"]) for x in cr) + " |")
        a("| Remuneration chargee | " + " | ".join(eur(-x["remuneration_chargee"]) for x in cr) + " |")
        a("| Interets d'emprunt | " + " | ".join(eur(-x["interets_emprunt"]) for x in cr) + " |")
        a("| **Resultat** | " + " | ".join("**" + eur(x["resultat"]) + "**" for x in cr) + " |")
        a("")

    a("## 5. Seuil de rentabilite")
    a("")
    a("| Annee | Charges a couvrir | Marge par piece | Pieces a vendre | Soit par mois |")
    a("|---|---:|---:|---:|---:|")
    for annee in ANNEES:
        s = res["seuils"][annee]
        a(f"| {annee.replace('an', 'Annee ')} | {eur(s['charges_a_couvrir'])} "
          f"| {eur(s['marge_par_piece'])} | {s['pieces_arrondi']} "
          f"| {s['pieces_par_mois']:.1f} |")
    a("")

    a("## 6. Plan de financement initial")
    a("")
    pf = res["plan_financement"]
    a("| Besoins | Montant |")
    a("|---|---:|")
    for k, v in pf["besoins"].items():
        a(f"| {k} | {eur(v)} |")
    a(f"| **Total des besoins** | **{eur(pf['total_besoins'])}** |")
    a("")
    a("| Ressources | Montant |")
    a("|---|---:|")
    for k, v in pf["ressources"].items():
        a(f"| {k} | {eur(v)} |")
    a(f"| **Total des ressources** | **{eur(pf['total_ressources'])}** |")
    a("")
    verdict = "equilibre" if abs(pf["ecart"]) < 1 else (
        "excedent" if pf["ecart"] > 0 else "MANQUE A FINANCER")
    a(f"Ecart ressources moins besoins : **{eur(pf['ecart'])}** ({verdict}).")
    a("")

    a("## 7. Tresorerie mois par mois, annee 1")
    a("")
    for scenario in ("prudent", "realiste"):
        t = res["tresoreries"][scenario]
        a(f"### Scenario {scenario}")
        a("")
        a("| Mois | Pieces | Encaissements | Decaissements | Solde |")
        a("|---|---:|---:|---:|---:|")
        for x in t["mois"]:
            a(f"| M{x['mois']} | {x['pieces']:.0f} | {eur(x['encaissements'])} "
              f"| {eur(x['decaissements'])} | {eur(x['solde'])} |")
        a("")
        alerte = " **Tresorerie negative : le plan ne tient pas en l'etat.**" if t["solde_min"] < 0 else ""
        a(f"Point bas : {eur(t['solde_min'])} au mois {t['mois_solde_min']}. "
          f"Solde en fin d'annee : {eur(t['solde_fin'])}.{alerte}")
        a("")

    return "\n".join(out)


# --------------------------------------------------------------------------


def main():
    f = H["filiere_retenue"]
    res = {
        "marque": H["marque"],
        "filiere_retenue": f,
        "marges": {nom: marge_unitaire(nom) for nom in H["filieres"]},
        "comptes_resultat": {s: compte_de_resultat(s, f) for s in SCENARIOS},
        "seuils": {a: seuil_rentabilite(a, f) for a in ANNEES},
        "plan_financement": plan_financement(f),
        "tresoreries": {s: tresorerie_an1(s, f) for s in SCENARIOS},
        "pointes": {
            nom: {
                "libelle": v["libelle"],
                "cout": cout_pointe(nom)[2],
                "prix_vente_ttc": marge_unitaire(f, nom)["prix_vente_ttc"],
                "marge_brute": marge_unitaire(f, nom)["marge_brute"],
                "taux_marge": marge_unitaire(f, nom)["taux_marge"],
                "stock_immobilise": H["stock_initial_pieces"] * (
                    H["filieres"][f]["cout_fabrication_unitaire"] + cout_pointe(nom)[2]),
            }
            for nom, v in H["pointe_or"]["variantes"].items()
        },
        "test": test_petite_echelle(),
        "annuite_pret": annuite_pret(),
    }
    (DOSSIER / "previsionnel.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    (DOSSIER / "previsionnel-tableaux.md").write_text(
        rendre_markdown(res), encoding="utf-8")

    print("Ecrit : previsionnel.json et previsionnel-tableaux.md")
    print()
    for nom, p in res["pointes"].items():
        print(f"  Pointe {nom:7} : embout {eur(p['cout'])}, vente {eur(p['prix_vente_ttc'])},"
              f" marge {eur(p['marge_brute'])} ({p['taux_marge']:.0%}),"
              f" stock immobilise {eur(p['stock_immobilise'])}")
    print()
    for nom in H["filieres"]:
        m = res["marges"][nom]
        print(f"  Marge par piece ({nom:7}) : {eur(m['marge_brute'])} ({m['taux_marge']:.0%})")
    print()
    for s in SCENARIOS:
        r = [x["resultat"] for x in res["comptes_resultat"][s]]
        print(f"  Resultat {s:10} : " + "  ".join(eur(x) for x in r))
    print()
    t = res["test"]
    print(f"  Test petite echelle : {eur(t['cout_total'])} pour {t['pieces']} pieces,"
          f" rentable des {t['pieces_pour_rentrer_dans_ses_frais']} vendues"
          f" ({t['part_du_budget_complet']:.0%} du budget complet)")
    pf = res["plan_financement"]
    print(f"  Besoins {eur(pf['total_besoins'])} / Ressources {eur(pf['total_ressources'])}"
          f" -> ecart {eur(pf['ecart'])}")
    for s in ("prudent", "realiste"):
        t = res["tresoreries"][s]
        print(f"  Tresorerie {s:9} : point bas {eur(t['solde_min'])} (M{t['mois_solde_min']}),"
              f" fin d'annee {eur(t['solde_fin'])}")


if __name__ == "__main__":
    main()
